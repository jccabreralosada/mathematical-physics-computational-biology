"""Original small, offline examples; not production parsers or clinical tools."""
from dataclasses import dataclass
from collections import Counter
from math import log2, log, sqrt, prod, isfinite, dist, hypot
from numbers import Real
from hashlib import sha256
import itertools
import json
import re
import sys

DNA=set("ACGTN")
def sequence(s, gaps=False):
    if not isinstance(s,str) or not s or set(s.upper())- (DNA|({'-'} if gaps else set())):
        raise ValueError("Expected nonempty DNA with A,C,G,T,N")
    return s.upper()

def parse_fasta(text):
    records={}; name=None; parts=[]
    def save():
        if name is not None:
            records[name]=sequence(''.join(parts))
    for line in text.splitlines():
        line=line.strip()
        if not line: continue
        if line.startswith('>'):
            save()
            fields=line[1:].split()
            if not fields or fields[0] in records: raise ValueError("Empty or duplicate FASTA ID")
            name=fields[0]; parts=[]
        else:
            if name is None: raise ValueError("Missing FASTA header")
            parts.append(line)
    save()
    if not records: raise ValueError("No records")
    return records

def parse_fastq(text):
    """Deliberately restricted, unwrapped four-line Phred+33 records."""
    lines=text.splitlines()
    if not lines or len(lines)%4: raise ValueError("Expected four-line records")
    records={}
    for i in range(0,len(lines),4):
        head,seq,sep,q=lines[i:i+4]
        if not head.startswith('@') or not head[1:].split() or not sep.startswith('+'):
            raise ValueError("Invalid record")
        name=head[1:].split()[0]; seq=sequence(seq)
        if name in records or (sep[1:].strip() and sep[1:].split()[0]!=name) or len(q)!=len(seq):
            raise ValueError("Invalid ID or quality length")
        scores=[ord(c)-33 for c in q]
        if any(not 0<=a<=93 for a in scores): raise ValueError("Invalid Phred+33")
        records[name]=(seq,scores)
    return records

def expected_errors(scores):
    if not scores or any(not 0<=x<=93 for x in scores): raise ValueError("Invalid quality")
    return sum(10**(-q/10) for q in scores)

def any_error_independent(scores):
    """Probability of at least one error, assuming calibrated independent errors."""
    expected_errors(scores)  # validate the same restricted Phred range
    return 1-prod(1-10**(-q/10) for q in scores)

def gc_summary(s):
    s=sequence(s); c=Counter(s); g=c['G']+c['C']; n=len(s)-c['N']
    return {'known':g/n if n else None,'bounds':(g/len(s),(g+c['N'])/len(s))}

def _integer_coordinates(*values):
    # Indices of discrete bases, not real-valued positions or booleans.
    return all(type(v) is int for v in values)

def gff_to_bed(a,b):
    if not _integer_coordinates(a,b) or not 1<=a<=b: raise ValueError("Invalid GFF interval")
    return a-1,b

def bed_to_gff(s,e):
    if not _integer_coordinates(s,e) or not 0<=s<e: raise ValueError("Invalid nonempty BED interval")
    return s+1,e

def overlap(a,b):
    if any(not _integer_coordinates(s,e) or not 0<=s<=e for s,e in (a,b)):
        raise ValueError("Invalid BED")
    return max(0,min(a[1],b[1])-max(a[0],b[0]))

def union_overlap(query, intervals):
    """Length covered by union; all BED intervals already on same reference/strand."""
    overlap(query, query)
    clipped=[]
    for s,e in intervals:
        if overlap(query,(s,e)):
            clipped.append((max(query[0],s),min(query[1],e)))
    total=0
    end=query[0]
    for s,e in sorted(clipped):
        total+=max(0,e-max(s,end))
        end=max(end,e)
    return total

def retain_mapping(flag, mapq, minimum=30):
    """Illustrative record filter, not a universal variant-calling rule."""
    if not isinstance(flag,int) or not 0<=flag<=65535 or not 0<=mapq<=255 or not 0<=minimum<=254:
        raise ValueError("Invalid flag or mapping quality")
    return not flag & (4|256|1024|2048) and mapq!=255 and mapq>=minimum

def cigar_consumption(cigar):
    terms=re.findall(r'([1-9][0-9]*)([MIDNSHP=X])',cigar)
    if not terms or ''.join(n+op for n,op in terms)!=cigar: raise ValueError("Invalid or missing CIGAR")
    return (sum(int(n) for n,op in terms if op in 'MIS=X'),
            sum(int(n) for n,op in terms if op in 'MDN=X'))

def sam_interval(pos,cigar):
    _,r=cigar_consumption(cigar)
    if not _integer_coordinates(pos) or pos<1 or r<1:
        raise ValueError("Requires integer mapped position and nonempty reference span")
    return pos-1,pos-1+r

def ppm(obs,ref):
    if ref<=0: raise ValueError("Mass reference must be positive")
    return 1e6*(obs-ref)/ref

def validate_axes(matrix,obs,var):
    return bool(obs and var and len(set(obs))==len(obs) and len(set(var))==len(var)
          and len(matrix)==len(obs) and all(len(row)==len(var) for row in matrix))

def reorder_rows(matrix, source_ids, target_ids):
    """Exact one-to-one key alignment; a partial join must be reported separately."""
    if (len(matrix)!=len(source_ids) or len(set(source_ids))!=len(source_ids)
        or len(set(target_ids))!=len(target_ids) or set(source_ids)!=set(target_ids)):
        raise ValueError("IDs do not define a complete unique correspondence")
    by_id=dict(zip(source_ids,matrix))
    return [by_id[key] for key in target_ids]

@dataclass
class Alignment:
    score:int
    x:str
    y:str
    x_span:tuple
    y_span:tuple
    matrix:list
    @property
    def identity(self):
        return sum(a==b for a,b in zip(self.x,self.y))/len(self.x) if self.x else None

def align(x,y,local=False,match=2,mismatch=-1,gap=-2):
    """Linear-gap DP. Deterministic ties: diagonal, up, left; local stop at zero."""
    x=sequence(x); y=sequence(y)
    if 'N' in x+y: raise ValueError("Scoring demo requires canonical bases")
    if not match>0 or not mismatch<=0 or not gap<0: raise ValueError("Invalid scoring scheme")
    m,n=len(x),len(y)
    f=[[0]*(n+1) for _ in range(m+1)]
    prev=[[None]*(n+1) for _ in range(m+1)]
    if not local:
        for i in range(1,m+1): f[i][0]=gap*i;prev[i][0]=(i-1,0)
        for j in range(1,n+1): f[0][j]=gap*j;prev[0][j]=(0,j-1)
    bi,bj=0,0
    for i in range(1,m+1):
        for j in range(1,n+1):
            candidates=[(f[i-1][j-1]+(match if x[i-1]==y[j-1] else mismatch),(i-1,j-1)),
                        (f[i-1][j]+gap,(i-1,j)),(f[i][j-1]+gap,(i,j-1))]
            value,parent=max(candidates,key=lambda t:t[0])
            if local and value<=0: value,parent=0,None
            f[i][j]=value;prev[i][j]=parent
            if value>f[bi][bj]: bi,bj=i,j
    i,j=(bi,bj) if local else (m,n)
    end=(i,j);score=f[i][j]; a=[];b=[]
    while prev[i][j] is not None:
        p,q=prev[i][j]
        a.append(x[i-1] if p!=i else '-');b.append(y[j-1] if q!=j else '-')
        i,j=p,q
    return Alignment(score,''.join(reversed(a)),''.join(reversed(b)),(i,end[0]),(j,end[1]),f)

def alignment_score(x,y,match=2,mismatch=-1,gap=-2):
    if len(x)!=len(y) or any(a==b=='-' for a,b in zip(x,y)): raise ValueError("Invalid alignment")
    return sum(gap if '-' in (a,b) else match if a==b else mismatch for a,b in zip(x,y))

def seed_hits(query,subject,k):
    if not isinstance(k,int) or k<1: raise ValueError("Invalid word length")
    q=sequence(query);s=sequence(subject)
    return set(q[i:i+k] for i in range(len(q)-k+1)) & set(s[i:i+k] for i in range(len(s)-k+1))

def evalue_example(bits,m,n):
    if m<=0 or n<=0: raise ValueError("Positive effective lengths")
    return m*n*2**(-bits)

def columns(msa):
    a=[sequence(s,True) for s in msa]
    if not a or len(set(map(len,a)))!=1: raise ValueError("MSA lengths differ")
    return list(zip(*a))

def sum_pairs(msa):
    return sum(0 if a==b=='-' else -2 if '-' in (a,b) else 2 if a==b else -1
        for col in columns(msa) for a,b in itertools.combinations(col,2))

def column_stats(col):
    cnt=Counter(c for c in col if c!='-');n=sum(cnt.values())
    return {'coverage':n/len(col),'entropy':-sum((v/n)*log(v/n) for v in cnt.values()) if n else None}

def p_distance(x,y,include_gaps=False):
    """Pairwise p-distance on an already aligned canonical DNA + gap pair."""
    x,y=sequence(x,True),sequence(y,True)
    if len(x)!=len(y) or 'N' in x+y:
        raise ValueError("Aligned canonical DNA required")
    pairs=[(a,b) for a,b in zip(x,y) if (a,b)!=('-','-')
           and (include_gaps or '-' not in (a,b))]
    return (sum(a!=b for a,b in pairs),len(pairs))

def pssm(msa,alpha=1):
    if alpha<=0: raise ValueError("Positive pseudocount")
    out=[]
    for col in columns(msa):
        cnt=Counter(c for c in col if c!='-')
        if set(cnt)-set("ACGT"): raise ValueError("Canonical letters only")
        total=sum(cnt.values())+4*alpha
        out.append({b:log2(4*(cnt[b]+alpha)/total) for b in 'ACGT'})
    return out

def scan_profile(motif,s):
    s=sequence(s)
    if not motif or 'N' in s: raise ValueError("Canonical letters and nonempty profile required")
    return [(i,sum(motif[j][c] for j,c in enumerate(s[i:i+len(motif)])))
            for i in range(len(s)-len(motif)+1)]

PI=(.5,.5)
TRANS=((.8,.2),(.3,.7))
EMIT=({'A':.75,'G':.25},{'A':.25,'G':.75})
def _validate_hmm(obs,pi,trans,emit):
    k=len(pi)
    if not obs or len(trans)!=k or len(emit)!=k or any(len(r)!=k for r in trans): raise ValueError("Dimensions")
    rows=[pi,*trans,*(tuple(r.values()) for r in emit)]
    if any(any(not 0<=v<=1 for v in row) or abs(sum(row)-1)>1e-10 for row in rows): raise ValueError("Probability rows")
    if any(c not in r for c in obs for r in emit): raise ValueError("Unknown observation")
    return k

def hmm(obs,pi=PI,trans=TRANS,emit=EMIT):
    """Short HMM; ordinary probabilities, no scaling; all states emit."""
    k=_validate_hmm(obs,pi,trans,emit)
    f=[pi[j]*emit[j][obs[0]] for j in range(k)];v=f[:];parents=[]
    for c in obs[1:]:
        f=[emit[j][c]*sum(f[i]*trans[i][j] for i in range(k)) for j in range(k)]
        bp=[max(range(k),key=lambda i:v[i]*trans[i][j]) for j in range(k)]
        v=[emit[j][c]*v[bp[j]]*trans[bp[j]][j] for j in range(k)]
        parents.append(bp)
    end=max(range(k),key=lambda j:v[j]);path=[end]
    for bp in reversed(parents): path.append(bp[path[-1]])
    return sum(f),v[end],tuple(reversed(path))

def scaled_forward(obs,pi=PI,trans=TRANS,emit=EMIT):
    """Log likelihood and final filtering probabilities; no silent states."""
    k=_validate_hmm(obs,pi,trans,emit)
    f=[pi[j]*emit[j][obs[0]] for j in range(k)]
    score=0.0
    for t,c in enumerate(obs):
        if t:
            f=[emit[j][c]*sum(f[i]*trans[i][j] for i in range(k)) for j in range(k)]
        factor=sum(f)
        if factor==0:
            return float('-inf'),None
        score+=log(factor)
        f=[v/factor for v in f]
    return score,tuple(f)

def rmsd(a,b):
    if not a or len(a)!=len(b) or any(len(x)!=3 for x in [*a,*b]): raise ValueError("3D correspondence required")
    try:
        if any(isinstance(v,bool) or not isinstance(v,Real) or not isfinite(v)
               for r in [*a,*b] for v in r):
            raise ValueError("Finite real 3D coordinates required")
        # Normalize distances before taking their norm; avoids squaring large coordinates.
        result=hypot(*(dist(r,s)/sqrt(len(a)) for r,s in zip(a,b)))
    except (OverflowError,TypeError) as exc:
        raise ValueError("Coordinates outside finite numeric range") from exc
    if not isfinite(result):
        raise ValueError("RMSD outside finite numeric range")
    return result

def centered_rmsd(a,b):
    """Translation-only optimal RMSD with correspondence fixed."""
    rmsd(a,b)  # validate correspondence and finite coordinates
    def center(points):
        mean=[sum(r[j]/len(points) for r in points) for j in range(3)]
        return [tuple(v-c for v,c in zip(r,mean)) for r in points]
    return rmsd(center(a),center(b))

FASTA=">query\nACGTAC\n>identical\nACGTAC\n>deletion\nACGAC\n>local\nTTACGTGG\n>control\nTTTTTT\n"
def project(gap=-2,k=3):
    records=parse_fasta(FASTA);q=records.pop('query');rows=[]
    for name,s in records.items():
        gl=align(q,s,gap=gap);lo=align(q,s,local=True,gap=gap)
        for a in (gl,lo):
            assert alignment_score(a.x,a.y,gap=gap)==a.score
            assert a.x.replace('-','')==q[slice(*a.x_span)]
            assert a.y.replace('-','')==s[slice(*a.y_span)]
        rows.append(dict(candidate=name,global_score=gl.score,local_score=lo.score,
                         local_identity=lo.identity,query_coverage=(lo.x_span[1]-lo.x_span[0])/len(q),
                         subject_coverage=(lo.y_span[1]-lo.y_span[0])/len(s),seeds=sorted(seed_hits(q,s,k))))
    return {'sha256':sha256(FASTA.encode()).hexdigest(),'python':sys.version.split()[0],
            'match':2,'mismatch':-1,'gap':gap,'seed_length':k,'results':rows}
if __name__=='__main__': print(json.dumps(project(),indent=2))
