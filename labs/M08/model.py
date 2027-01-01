"""M08 original, dependency-free models for short artificial records only."""
from dataclasses import dataclass
from collections import Counter
from hashlib import sha256
from math import exp, expm1, isfinite, lgamma, log
from numbers import Integral, Real
import json
import random
import re
import argparse
from pathlib import Path

def _integer(value):
    """Counts, base indices and Phred codes are integers, not booleans."""
    return isinstance(value, Integral) and not isinstance(value, bool)

def _finite_real(value):
    try:
        return isinstance(value, Real) and not isinstance(value, bool) and isfinite(value)
    except (TypeError, OverflowError):
        return False

@dataclass(frozen=True)
class Read:
    name: str
    seq: str
    q: tuple[int, ...]
    def __post_init__(self):
        if not self.name or any(c.isspace() for c in self.name) or not self.seq or any(c not in 'ACGTN' for c in self.seq):
            raise ValueError('Invalid artificial read')
        if len(self.q) != len(self.seq) or any(not _integer(q) or not 0<=q<=93 for q in self.q):
            raise ValueError('Invalid Phred qualities')
def parse_fastq(text):
    lines=text.splitlines()
    if len(lines)%4: raise ValueError('Incomplete FASTQ')
    out=[]
    for i in range(0,len(lines),4):
        h,s,plus,q=lines[i:i+4]
        if not h.startswith('@') or plus!='+': raise ValueError('Expected four-line teaching format')
        out.append(Read(h[1:],s,tuple(ord(c)-33 for c in q)))
    if len({r.name for r in out})!=len(out): raise ValueError('Duplicate IDs')
    return out
def fastq(reads):
    return ''.join(f'@{r.name}\n{r.seq}\n+\n'+''.join(chr(q+33) for q in r.q)+'\n' for r in reads)
def selected_fraction(p,ra,rb):
    if not all(_finite_real(v) and 0<=v<=1 for v in (p,ra,rb)) or p*ra+(1-p)*rb==0: raise ValueError('Invalid selection')
    return p*ra/(p*ra+(1-p)*rb)
def majority_error(p):
    if not _finite_real(p) or not 0<=p<=1: raise ValueError('Invalid probability')
    return 3*p*p*(1-p)+p**3
def pair_geometry(f,l1,l2):
    if not all(_integer(v) for v in (f,l1,l2)) or not (0<l1<=f and 0<l2<=f): raise ValueError('Invalid fragment')
    o=max(0,l1+l2-f)
    return {'overlap':o,'observed':l1+l2-o,'unobserved':f-l1-l2+o}
def n50(lengths):
    if not lengths or any(not _integer(v) or v<=0 for v in lengths): raise ValueError('Invalid lengths')
    s=0; total=sum(lengths)
    for l in sorted(lengths,reverse=True):
        s+=l
        if 2*s>=total: return l
def poisson_breadth(c,k=1):
    if not _finite_real(c) or c<0 or not _integer(k) or k<1:
        raise ValueError('Invalid coverage')
    # Avoid powers/factorials and subtraction of a nearly unit CDF.
    if c==0:return 0.0
    if k==1:return -expm1(-c)
    if k<=c:
        j=k-1
        term=exp(j*log(c)-c-lgamma(j+1))
        lower=term
        while j>0:
            term*=j/c
            j-=1
            updated=lower+term
            if updated==lower:break
            lower=updated
        return min(1.0,max(0.0,1-lower))
    j=k
    term=exp(j*log(c)-c-lgamma(j+1))
    upper=term
    while term:
        j+=1
        term*=c/j
        updated=upper+term
        if updated==upper:break
        upper=updated
    return min(1.0,max(0.0,upper))
def depth_stats(depth):
    if not depth or any(not _integer(d) or d<0 for d in depth): raise ValueError('Invalid depth')
    return {'mean':sum(depth)/len(depth),'breadth1':sum(d>=1 for d in depth)/len(depth),'breadth2':sum(d>=2 for d in depth)/len(depth),'depth':depth}
def circular_depth(g,n,l,seed=42):
    if not all(_integer(v) for v in (g,n,l)) or not (g>0 and 0<l<=g and n>=0): raise ValueError('Invalid dimensions')
    rng=random.Random(seed);d=[0]*g
    for _ in range(n):
        s=rng.randrange(g)
        for j in range(l):d[(s+j)%g]+=1
    return d
def qc(reads):
    reads=list(reads)  # consume an iterable once; reuse the same observations
    if len({r.name for r in reads})!=len(reads):raise ValueError('Duplicate IDs')
    q=[q for r in reads for q in r.q];s=''.join(r.seq for r in reads)
    known=sum(c in 'ACGT' for c in s)
    positions=[]
    for j in range(max((len(r.seq) for r in reads),default=0)):
        v=[r.q[j] for r in reads if len(r.seq)>j]
        positions.append({'position':j+1,'n':len(v),'mean_q':sum(v)/len(v),'q30':sum(q>=30 for q in v)/len(v)})
    return {'reads':len(reads),'bases':len(q),'q30':sum(v>=30 for v in q)/len(q) if q else None,
            'expected_errors':sum(10**(-v/10) for v in q),'gc_known':sum(c in 'GC' for c in s)/known if known else None,
            'n_fraction':s.count('N')/len(s) if s else None,'positions':positions}
def trim(read,suffix='',min_tail_q=0,min_len=1):
    if not _integer(min_len) or min_len<1 or not _integer(min_tail_q) or not 0<=min_tail_q<=93 or any(c not in 'ACGT' for c in suffix):raise ValueError('Invalid policy')
    end=len(read.seq)
    if suffix and read.seq.endswith(suffix):end-=len(suffix)
    while end and read.q[end-1]<min_tail_q:end-=1
    return Read(read.name,read.seq[:end],read.q[:end]) if end>=min_len else None
def trim_pairs(pairs,**kwargs):
    paired=[];orphans=[];dropped=0;seen=set()
    for a,b in pairs:
        if not (a.name.endswith('/1') and b.name.endswith('/2') and a.name[:-2]==b.name[:-2]):raise ValueError('Mismatched mates in teaching convention')
        if a.name[:-2] in seen:raise ValueError('Duplicate pair ID')
        seen.add(a.name[:-2])
        x,y=trim(a,**kwargs),trim(b,**kwargs)
        if x and y:paired.append((x,y))
        elif x or y:orphans.append(x or y)
        else:dropped+=1
    return paired,orphans,dropped
def revcomp(seq):
    if any(c not in 'ACGTN' for c in seq):raise ValueError('Invalid DNA')
    return seq.translate(str.maketrans('ACGTN','TGCAN'))[::-1]
def hits(ref,seq):
    if not ref or not seq or any(c not in 'ACGTN' for c in ref+seq): raise ValueError('Invalid sequence')
    # N is unknown, never treat it as a confirmed identical base.
    if 'N' in seq:return []
    return [(i,strand) for strand,query in (('+',seq),('-',revcomp(seq))) for i in range(len(ref)-len(query)+1) if ref[i:i+len(query)]==query]
def cigar_positions(pos,cigar):
    if not _integer(pos) or pos<1:raise ValueError('POS is a positive 1-based integer')
    ops=re.findall(r'([1-9][0-9]*)([MIDNSHP=X])',cigar)
    if not ops or ''.join(a+b for a,b in ops)!=cigar:raise ValueError('Invalid CIGAR')
    r=pos-1;q=0;observed=[]
    for num,op in ops:
        a=int(num)
        if op in 'M=X':observed.extend(range(r,r+a))
        if op in 'MDN=X':r+=a
        if op in 'MIS=X':q+=a
    if r==pos-1:raise ValueError('Mapped teaching interval must consume reference')
    return {'bed':(pos-1,r),'query':q,'observed':observed}
REF='ACGTTAGGCTACCATGGAATAGGCTGCTTAC'
READS=[Read('clean','ACGTT',(35,)*5),Read('adapter','ACCATGCCC',(35,)*9),
       Read('tail','GGAATCC',(35,)*5+(8,8)),Read('ambiguous','AGGCT',(35,)*5),
       Read('control','AAAAAA',(35,)*6)]
def evaluate(ref,reads,policy=None):
    reads=list(reads)
    if not ref or any(c not in 'ACGTN' for c in ref):
        raise ValueError('Invalid reference')
    if len({r.name for r in reads})!=len(reads):
        raise ValueError('Duplicate IDs')
    retained=[];states={};depth=[0]*len(ref);mapped_bases=0
    for r in reads:
        rr=trim(r,**policy) if policy is not None else r
        if rr is None:states[r.name]={'status':'discarded','hits':[]};continue
        retained.append(rr);h=hits(ref,rr.seq)
        states[r.name]={'status':'unique' if len(h)==1 else 'multiple' if h else 'unmapped','hits':h}
        if len(h)==1:
            i,_=h[0];mapped_bases+=len(rr.seq)
            for j in range(i,i+len(rr.seq)):depth[j]+=1
    assert sum(depth)==mapped_bases
    counts=dict(Counter(x['status'] for x in states.values()))
    return {'qc':qc(retained),'states':states,'counts':counts,'coverage':depth_stats(depth),'mapped_bases':mapped_bases,
            'unique_rate':counts.get('unique',0)/len(retained) if retained else None}
def project():
    policy={'suffix':'CCC','min_tail_q':20,'min_len':4}
    before=evaluate(REF,READS);after=evaluate(REF,READS,policy)
    return {'reference_length':len(REF),'reference_sha256':sha256(REF.encode()).hexdigest(),
            'reads_sha256':sha256(fastq(READS).encode()).hexdigest(),'policy':policy,'before':before,'after':after}
def export(folder):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=False)
    (folder/'ref.fa').write_text('>toy\n'+REF+'\n')
    (folder/'reads.fq').write_text(fastq(READS))
    # Separate random artificial strings for optional tool-interface exercises.
    rng=random.Random(2026)
    ref=''.join(rng.choice('ACGT') for _ in range(600))
    records=[Read(f'longer{i}',ref[start:start+100],(35,)*100) for i,start in enumerate((20,120,240,440))]
    (folder/'tool_ref.fa').write_text('>toy_longer\n'+ref+'\n')
    (folder/'tool_reads.fq').write_text(fastq(records))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--export',help='new directory for artificial reference and reads');args=p.parse_args()
    if args.export:export(args.export)
    print(json.dumps(project(),indent=2))
