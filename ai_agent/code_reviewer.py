
from pathlib import Path
import os

from dotenv import load_dotenv
from openai import OpenAI


ROOT = Path(__file__).resolve().parent.parent

load_dotenv(ROOT / ".env")


def review_code():
    """使用咚咚妞 API 分析 Python 程式碼與測試結果"""

    api_key = os.getenv("OPENAI_API_KEY")
    base_url = os.getenv("OPENAI_BASE_URL")
    model = os.getenv("OPENAI_MODEL")

    if not api_key:
        print("錯誤：找不到 OPENAI_API_KEY")
        return

    if not base_url or not model:
        print("錯誤：請確認 API 網址及模型設定")
        return

    client = OpenAI(
        api_key=api_key,
        base_url=base_url
    )

    code_path = ROOT / "src" / "main.py"
    code = code_path.read_text(encoding="utf-8")

    test_path = ROOT / "test_output.txt"

    if test_path.exists():
        test_result = test_path.read_text(encoding="utf-8")
    else:
        test_result = "找不到測試結果檔案。"

    prompt = f"""
你是一位專業的 Python 程式碼審查工程師。

請分析以下 Python 程式碼與 pytest 測試結果。

【Python 程式碼】
{code}

【pytest 測試結果】
{test_result}

請使用繁體中文產生分析報告，內容包含：

1. 程式碼中存在的問題。
2. 錯誤發生的原因。
3. 建議的修正方式。
4. 修正後的程式碼。
5. 其他改善建議。

請注意：
只提供分析與建議，不要直接修改原始程式碼檔案。
"""

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        report = response.choices[0].message.content or ""

        report_path = ROOT / "ai_report.md"
        report_path.write_text(report, encoding="utf-8")

        print("AI 程式碼分析完成！")
        print(f"報告位置：{report_path}")

    except Exception as e:
        print("===== API ERROR DETAILS =====")
        print("Error type:", type(e).__name__)
        print("Error message:", str(e))

        if hasattr(e, "status_code"):
            print("Status code:", e.status_code)

        if hasattr(e, "response"):
            print("Response body:", e.response.text)

        raise


if __name__ == "__main__":
    review_code()
