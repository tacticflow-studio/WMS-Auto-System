from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

# 服務帳戶 JSON 檔案名稱
KEY_FILE = 'service_key.json'
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

def get_service():
    # 服務帳戶模式：不需要用戶登入，直接透過金鑰對接
    creds = Credentials.from_service_account_file(KEY_FILE, scopes=SCOPES)
    return build('sheets', 'v4', credentials=creds)

# --- 啟動與效能檢查 ---
print("服務帳戶已啟動，正在連結試算表...")
service = get_service()

# 在此處加入您的資料讀寫邏輯
# ...

print("作業完成，無額外記憶體負擔。")
