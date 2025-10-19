import os, argparse
from dotenv import load_dotenv
import tableauserverclient as TSC

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", default=os.getenv("TABLEAU_PROJECT","Default"))
    parser.add_argument("--outdir", default="tableau/exports")
    args = parser.parse_args()
    os.makedirs(args.outdir, exist_ok=True)

    load_dotenv()
    server = os.getenv("TABLEAU_SERVER")
    site = os.getenv("TABLEAU_SITE","")
    tname = os.getenv("TABLEAU_TOKEN_NAME")
    tsecret = os.getenv("TABLEAU_TOKEN_SECRET")
    if not all([server, tname, tsecret]):
        raise SystemExit("Missing Tableau env vars.")

    s = TSC.Server(server, use_server_version=True)
    auth = TSC.PersonalAccessTokenAuth(tname, tsecret, site_id=site or "")
    with s.auth.sign_in(auth):
        projs, _ = s.projects.get()
        pid = next((p.id for p in projs if p.name == args.project), None)
        if not pid: raise SystemExit(f"Project '{args.project}' not found")
        req = TSC.RequestOptions()
        req.filter.add(TSC.Filter(TSC.RequestOptions.Field.ProjectId, TSC.RequestOptions.Operator.Equals, pid))
        wbs, _ = s.workbooks.get(req)
        for wb in wbs:
            path = os.path.join(args.outdir, f"{wb.name}.twb")
            print(f"Downloading {wb.name} -> {path}")
            s.workbooks.download(wb.id, path, no_extract=True)

if __name__ == "__main__":
    main()
