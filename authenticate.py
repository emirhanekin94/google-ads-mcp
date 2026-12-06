import os
import sys
from pathlib import Path
from dotenv import load_dotenv, set_key

env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

try:
    from google_auth_oauthlib.flow import InstalledAppFlow
except ImportError:
    print("Hata: google-auth-oauthlib yüklü değil.")
    sys.exit(1)

SCOPES = [
    "https://www.googleapis.com/auth/adwords",
    # Needed for offline conversion uploads ("Kapanan İş"): Google closed UploadClickConversions to new
    # integrations and requires the Data Manager API instead.
    "https://www.googleapis.com/auth/datamanager",
]

def main():
    print("=" * 60)
    print("   Google Ads API - OAuth Yetkilendirme Aracı")
    print("=" * 60)
    
    client_id = os.getenv("GOOGLE_ADS_CLIENT_ID", "").strip()
    client_secret = os.getenv("GOOGLE_ADS_CLIENT_SECRET", "").strip()

    if not client_id:
        client_id = input("\nLütfen Client ID'nizi yapıştırın: ").strip()
    if not client_secret:
        client_secret = input("Lütfen Client Secret'ınızı yapıştırın: ").strip()

    if not client_id or not client_secret:
        print("Hata: Client ID veya Client Secret boş olamaz.")
        sys.exit(1)

    client_config = {
        "installed": {
            "client_id": client_id,
            "client_secret": client_secret,
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "redirect_uris": ["http://localhost", "urn:ietf:wg:oauth:2.0:oob"]
        }
    }

    flow = InstalledAppFlow.from_client_config(client_config, scopes=SCOPES)
    
    print("\nTarayıcınız açılıyor... Lütfen MCC Google hesabınızla giriş yapıp izin verin.")
    credentials = flow.run_local_server(port=0, prompt="consent", access_type="offline")

    refresh_token = credentials.refresh_token
    print("\n" + "=" * 60)
    print("BAŞARILI! Refresh Token alındı:")
    print(refresh_token)
    print("=" * 60)

    # .env dosyasına otomatik kaydet
    if not env_path.exists():
        env_path.touch()

    set_key(str(env_path), "GOOGLE_ADS_CLIENT_ID", client_id)
    set_key(str(env_path), "GOOGLE_ADS_CLIENT_SECRET", client_secret)
    set_key(str(env_path), "GOOGLE_ADS_REFRESH_TOKEN", refresh_token)
    print(f"\n[OK] Bilgiler '{env_path}' dosyasına güvenle kaydedildi.")

if __name__ == "__main__":
    main()

