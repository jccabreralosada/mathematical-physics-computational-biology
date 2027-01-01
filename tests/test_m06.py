import json
from pathlib import Path
import unittest
from math import isclose
# Core tests remain runnable on the original stdlib CI. The scientific job
# explicitly runs all library checks with M06 requirements installed.
from importlib.util import find_spec
ROOT=Path(__file__).resolve().parents[1]
class TestM06Structure(unittest.TestCase):
    def test_curriculum(self):
        m=json.loads((ROOT/"modules/M06/module.json").read_text())
        self.assertEqual(m["study_hours"],30)
        self.assertEqual(len(m["units"]),6)
        self.assertEqual(len(m["required_objectives"]),36)
        self.assertEqual(len(m["coverage"]),36)
    def test_notebook_structure(self):
        n=json.loads((ROOT/"labs/M06/M06.ipynb").read_text())
        self.assertEqual(n["nbformat"],4)
        self.assertTrue(all(c["source"] for c in n["cells"]))
        self.assertEqual(len({c["id"] for c in n["cells"]}),len(n["cells"]))
@unittest.skipUnless(all(find_spec(n) for n in ("numpy","pandas","scipy","sklearn")),"Scientific dependencies: dedicated M06 CI")
class TestM06Scientific(unittest.TestCase):
    def setUp(self):
        from labs.M06 import model
        self.m=model
    def test_mean_numeric(self):
        m=self.m
        self.assertEqual(m.mean_signal([1,2,3]),2)
        with self.assertRaises(ValueError):m.mean_signal([])
        with self.assertRaises(ValueError):m.mean_signal([float("nan")])
        x,r,v,e=m.numeric_controls()
        self.assertTrue(m.np.allclose(x,[2,1]));self.assertLess(r,1e-10)
        self.assertTrue(isclose(v,1/3,abs_tol=1e-10))
    def test_contract_edges_and_group_folds(self):
        m=self.m
        self.assertFalse(isclose(1e-12,0))
        self.assertTrue(isclose(1e-12,0,abs_tol=1e-10))
        with self.assertRaises(ValueError):m.mean_signal([10**400])
        for shape in ((0,2),(2,0)):
            with self.assertRaises(ValueError):m.normalize_counts(m.np.empty(shape))
        a,b=m.synthetic()
        bad=a.copy();bad.loc[0,"replicate"]=m.np.nan
        with self.assertRaises(ValueError):m.aggregate(bad,b)
        bad=a.copy();bad.loc[0,"marker_a"]=m.np.inf
        with self.assertRaises(ValueError):m.aggregate(bad,b)
        bad=b.copy();bad.loc[0,"batch"]=None
        with self.assertRaises(ValueError):m.aggregate(a,bad)
        self.assertEqual(m.aggregate(a,b).marker_b.isna().sum(),2)
        from sklearn.model_selection import GroupKFold
        g=m.np.repeat(m.np.arange(4),2)
        X=m.np.zeros((8,1))
        seen=[]
        for train,test in GroupKFold(2).split(X,groups=g):
            self.assertTrue(set(g[train]).isdisjoint(g[test]))
            seen.extend(set(g[test]))
        self.assertEqual(sorted(seen),list(range(4)))
        with self.assertRaises(ValueError):list(GroupKFold(5).split(X,groups=g))
    def test_cardinality(self):
        m=self.m;a,b=m.synthetic()
        self.assertEqual(len(m.join_metadata(a,b)),120)
        with self.assertRaises(ValueError):m.join_metadata(a,m.pd.concat([b,b.iloc[:1]]))
        with self.assertRaises(ValueError):m.join_metadata(a,b.iloc[1:])
        with self.assertRaises(ValueError):m.aggregate(m.pd.concat([a,a.iloc[:1]]),b)
        self.assertEqual(len(m.aggregate(a,b)),40)
    def test_depth_units_and_reconciliation(self):
        m=self.m
        x=[12,16]
        self.assertEqual(m.mean_signal([v-2 for v in x]),12)
        self.assertEqual(x,[12,16])
        for bad in ([True],["12"],[float("inf")],[1e308,1e308]):
            with self.assertRaises(ValueError):m.mean_signal(bad)
        cells=m.pd.DataFrame({"donor":["D01"]*2+["D02"]*4,
                              "value":[1,3,4,4,6,6]})
        self.assertEqual(cells.value.mean(),4)
        self.assertEqual(cells.groupby("donor").value.mean().mean(),3.5)
        a=m.pd.DataFrame({"donor":["D01","D02","D03"],"value":[2,4,12]})
        b=m.pd.DataFrame({"donor":["D01","D02","D03"],"batch":["B1","B2","B1"]})
        self.assertEqual(m.join_metadata(a,b.iloc[::-1]).value.mean(),6)
        corrupted=m.pd.concat([b.iloc[1:],b.iloc[2:]])
        faulty=a.merge(corrupted,on="donor")
        self.assertEqual(len(faulty),len(a))
        self.assertAlmostEqual(faulty.value.mean(),28/3)
        with self.assertRaises(ValueError):m.join_metadata(a,corrupted)
        with self.assertRaises(ValueError):m.join_metadata(a,b.iloc[1:])
    def test_collision_experiment(self):
        m=self.m
        from itertools import product
        self.assertEqual(m.collision_probability(0,3),0)
        self.assertEqual(m.collision_probability(1,3),0)
        self.assertEqual(m.collision_probability(4,3),1)
        self.assertAlmostEqual(m.collision_probability(2,3),1/3)
        self.assertAlmostEqual(m.collision_probability(23),0.5072972343)
        rows=m.np.array(list(product(range(3), repeat=2)))
        self.assertEqual(m.collision_flags(rows).sum(),3)
        self.assertEqual(m.collision_experiment(0,3,17)["hits"],0)
        self.assertEqual(m.collision_experiment(4,3,17)["hits"],17)
        a=m.collision_experiment(23,365,10000,131,42)
        b=m.collision_experiment(23,365,10000,131,42,method="scalar")
        self.assertEqual(a["hits"],b["hits"])
        self.assertEqual(a,m.collision_experiment(23,365,10000,131,42))
        self.assertLess(abs(a["estimate"]-a["exact"]),0.025)
        self.assertEqual(a["array_bytes"],131*(16*23+23))
        self.assertTrue(0<=a["lo"]<=a["estimate"]<=a["hi"]<=1)
        with self.assertRaises(ValueError):m.collision_probability(-1,3)
        with self.assertRaises(ValueError):m.collision_experiment(2,batch=0)
    def test_quantitative_u03_u04(self):
        m=self.m
        A=m.np.array([[1.,1.],[1.,1.001]])
        self.assertTrue(m.np.allclose(m.np.linalg.solve(A,[3,3.002]),[1,2]))
        self.assertTrue(m.np.allclose(m.np.linalg.solve(A,[3,3.003]),[0,3]))
        d=m.np.array([2,1,2])
        self.assertAlmostEqual(d.mean(),5/3)
        self.assertAlmostEqual(d.std(ddof=1)/m.np.sqrt(3),1/3)
        S=m.csr_matrix([[0,2,0],[3,0,0],[1,0,4]])
        self.assertEqual(S.sum(),10)
        self.assertEqual(m.np.asarray(S.sum(axis=0)).ravel().tolist(),[4,2,4])
    def test_normalize(self):
        m=self.m;q=m.normalize_counts([[10,30],[20,60]])
        self.assertTrue(m.np.allclose(q.sum(axis=1),1e6));self.assertTrue(m.np.allclose(q[0],q[1]))
        large = m.normalize_counts([[2e302,1e302]])
        self.assertTrue(m.np.isfinite(large).all())
        self.assertTrue(m.np.allclose(large, [[2e6/3,1e6/3]]))
        self.assertTrue(m.np.allclose(large.sum(axis=1),1e6))
        for bad in [[[0,0]],[[1,-1]],[[float("nan"),1]],
                    [[float("inf"),1]],[[1.2e308,1.2e308]]]:
            with self.assertRaises(ValueError):m.normalize_counts(bad)
    def test_gc(self):
        m=self.m
        self.assertEqual(m.gc_bounds("GGNN"),{"length":4,"known_fraction":1.,"lower":.5,"upper":1.})
        self.assertIsNone(m.gc_bounds("NN")["known_fraction"])
        with self.assertRaises(ValueError):m.gc_bounds("ABC")
    def test_u05_u06_quantitative(self):
        m=self.m
        q=m.pooled_gc(["ACGTAC","GGNN"])
        self.assertEqual(q, {"length":10,"gc":5,"unknown":2,
                            "known_fraction":.625,"lower":.5,"upper":.7})
        self.assertEqual(m.pooled_gc(["ACGTAC","GGAA"])["lower"],q["lower"])
        self.assertEqual(m.pooled_gc(["ACGTAC","GGCC"])["upper"],q["upper"])
        self.assertIsNone(m.pooled_gc(["NN"])["known_fraction"])
        with self.assertRaises(ValueError):m.pooled_gc([])
        meta=m.pd.DataFrame({"condition":[1,0]},index=["S2","S1"])
        aligned=m.align_observations(["S1","S2"],meta)
        self.assertEqual(aligned.condition.tolist(),[0,1])
        self.assertTrue(aligned.equals(m.align_observations(["S1","S2"],meta.iloc[::-1])))
        with self.assertRaises(ValueError):m.align_observations(["S1","S9"],meta)
        with self.assertRaises(ValueError):m.align_observations(["S1","S2"],meta.iloc[[0,0]])
        self.assertEqual(m.donor_leakage_demo(),{"row_accuracy":1.,"donor_accuracy":0.,
                            "baseline":.5,"heldout_predictions":[0,1]})
        donor=m.project()[0]
        copy=donor.copy()
        before=m.frame_hash(donor)
        copy.loc[0,"marker_a"]+=1
        self.assertNotEqual(before,m.frame_hash(copy))
        self.assertEqual(before,m.frame_hash(donor))
    def test_project(self):
        m=self.m;d,tr,te,p,r=m.project()
        self.assertEqual((len(d),len(tr),len(te)),(40,28,12))
        self.assertTrue(set(tr.donor).isdisjoint(te.donor))
        self.assertTrue(m.np.allclose(p[0].statistics_,tr[m.FEATURES].median()))
        self.assertTrue(m.np.allclose(p[1].mean_,p[0].transform(tr[m.FEATURES]).mean(axis=0)))
        self.assertEqual(r["missing_donors"],2)
        self.assertEqual(sum(map(sum,r["confusion"])),12)
        self.assertEqual(r,m.project()[-1])
        self.assertEqual(m.frame_hash(d),m.frame_hash(m.project()[0]))
        self.assertEqual(m.pd.crosstab(d.condition,d.batch).values.tolist(),[[10,10],[10,10]])
        self.assertEqual(m.pd.crosstab(m.project(confounded=True)[0].condition,m.project(confounded=True)[0].batch).values.tolist(),[[20,0],[0,20]])
    @unittest.skipUnless(find_spec("Bio"),"Biopython in dedicated M06 CI")
    def test_biopython(self):
        records=self.m.bio_records()
        self.assertEqual([r.id for r in records],["synthetic_a","synthetic_b"])
        self.assertEqual(str(records[0].seq.reverse_complement()),"GTACGT")
        self.assertEqual(records[0].seq.reverse_complement().reverse_complement(),records[0].seq)
        with self.assertRaises(ValueError):self.m.bio_records(">x one\nAA\n>x two\nGC\n")
        with self.assertRaises(ValueError):self.m.bio_records(">x\nAB\n")
        with self.assertRaises(ValueError):self.m.bio_records("")
    @unittest.skipUnless(find_spec("anndata"),"AnnData in dedicated M06 CI")
    def test_anndata(self):
        import tempfile
        import anndata as ad
        a=self.m.make_anndata()
        self.assertEqual(a.shape,(2,3))
        self.assertEqual(a[["S2"],["G3","G1"]].X.toarray().tolist(),[[5,4]])
        with tempfile.TemporaryDirectory() as p:
            fname=Path(p)/"test.h5ad";a.write_h5ad(fname);b=ad.read_h5ad(fname)
            self.assertEqual(list(a.obs_names),list(b.obs_names))
            self.assertEqual(list(a.var_names),list(b.var_names))
            self.assertEqual((a.layers["counts"]!=b.layers["counts"]).nnz,0)
            self.assertEqual((a.X!=b.X).nnz,0)
            self.assertEqual(list(a.obs.batch),list(b.obs.batch))

    def test_project_design_rank_and_frozen_transform(self):
        m=self.m
        for confounded in (False,True):
            d,tr,te,pipe,metrics=m.project(seed=42,confounded=confounded)
            design=m.np.column_stack([m.np.ones(len(d)),
                d.condition.to_numpy(dtype=float),d.batch.eq("B1").to_numpy(dtype=float)])
            self.assertEqual(m.np.linalg.matrix_rank(design),2 if confounded else 3)
            self.assertTrue(set(tr.donor).isdisjoint(te.donor))
            before=tuple(a.copy() for a in (pipe[0].statistics_,pipe[1].mean_,pipe[2].coef_))
            shifted=te[m.FEATURES].copy()
            shifted["marker_a"]+=100
            pipe.predict(shifted)
            after=(pipe[0].statistics_,pipe[1].mean_,pipe[2].coef_)
            self.assertTrue(all(m.np.array_equal(a,b) for a,b in zip(before,after)))
