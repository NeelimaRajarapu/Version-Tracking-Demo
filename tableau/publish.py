import argparse, os
from dotenv import load_dotenv
import tableauserverclient as TSC

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workbook", required=True)
    parser.add_argument("--project", default=os.getenv("TABLEAU_PROJECT","Default"))
    args = parser.parse_args()

    load_dotenv()
    server_url = os.getenv("TABLEAU_SERVER")
    site = os.getenv("TABLEAU_SITE","")
    token_name = os.getenv("TABLEAU_TOKEN_NAME")
    token_secret = os.getenv("TABLEAU_TOKEN_SECRET")
    if not all([server_url, token_name, token_secret]):
        raise SystemExit("Missing Tableau env vars. See .env.example")

    server = TSC.Server(server_url, use_server_version=True)
    auth = TSC.PersonalAccessTokenAuth(token_name, token_secret, site_id=site or "")

    with server.auth.sign_in(auth):
        projects, _ = server.projects.get()
        project_id = next((p.id for p in projects if p.name == args.project), None)
        if not project_id:
            raise SystemExit(f"Project '{args.project}' not found.")
        wb_item = TSC.WorkbookItem(project_id)
        print(f"Publishing {args.workbook} to project '{args.project}'...")
        new_wb = server.workbooks.publish(wb_item, args.workbook, mode=TSC.Server.PublishMode.Overwrite)
        print(f"Published: {new_wb.name} ({new_wb.id})")

if __name__ == "__main__":
    main()
