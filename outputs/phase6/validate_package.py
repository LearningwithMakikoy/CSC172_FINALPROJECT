"""Verify frozen outputs without refitting; only deserialize trusted joblib with --trusted-model."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

def validate(root, trusted_model=False):
    root=Path(root)
    manifest=json.loads((root/"manifest.json").read_text(encoding="utf-8"))
    for item in manifest["files"]:
        p=root/item["path"]
        assert p.is_file() and p.stat().st_size==item["bytes"] and hashlib.sha256(p.read_bytes()).hexdigest()==item["sha256"], f"Integrity failure: {p}"
    cfg=json.loads((root/"model/final_model_config.json").read_text(encoding="utf-8"))
    data=pd.read_csv(root/"data/final_assignments.csv",float_precision="round_trip"); clean=pd.read_csv(root/"data/cleaned_city_years.csv",float_precision="round_trip",low_memory=False)
    f=cfg["feature_order"]; raw=data[f].to_numpy(dtype=float)
    assert np.isfinite(raw).all() and (raw>=0).all()
    assert not data.duplicated(["country","city"]).any() and not clean.duplicated(["country","city","year"]).any()
    assert len(data)==2922 and len(clean)==55011 and cfg["final_k"]==2
    assert data.cluster.value_counts().sort_index().tolist()==[1844,1078]
    z=(np.log1p(raw)-np.array(cfg["scaler_mean"]))/np.array(cfg["scaler_scale"])
    centers=np.array(cfg["centers"]); raw_labels=((z[:,None,:]-centers[None,:,:])**2).sum(axis=2).argmin(axis=1)
    ranked=np.array([cfg["ranked_label_map"][str(i)] for i in raw_labels]); np.testing.assert_array_equal(ranked,data.cluster.to_numpy())
    matrix=pd.read_csv(root/"data/standardized_features.csv",float_precision="round_trip")
    pd.testing.assert_frame_equal(matrix[["country","city","year"]],data[["country","city","year"]])
    np.testing.assert_allclose(z,matrix[f].to_numpy(),rtol=1e-12,atol=1e-12)
    profiles=pd.read_csv(root/"tables/final_profiles.csv")
    for _,r in profiles.iterrows():
        g=data[data.cluster.eq(r.cluster)]; assert len(g)==r.n_cities
        for p,lim in {"pm25":5,"pm10":15,"no2":10}.items():
            np.testing.assert_allclose(g[p].median(),r[f"median_{p}"],atol=1e-10); assert g[p].gt(lim).sum()==r[f"above_{p}_n"]
    if trusted_model:
        import joblib
        bundle=joblib.load(root/"model/final_model.joblib"); assert bundle["feature_order"]==f
        labels=bundle["pipeline"].predict(data[f]); mapped=[bundle["ranked_label_map"][int(i)] for i in labels]; np.testing.assert_array_equal(mapped,ranked)
    return {"manifest_files_verified":len(manifest["files"]),"assignments_verified":len(data),"cleaned_rows_checked":len(clean),"portable_centroid_replay":"PASS","joblib_replay":"PASS" if trusted_model else "NOT RUN (opt in for trusted file)"}
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("--root",type=Path,default=Path(__file__).resolve().parent); parser.add_argument("--trusted-model",action="store_true"); args=parser.parse_args(); print(json.dumps(validate(args.root,args.trusted_model),indent=2))
