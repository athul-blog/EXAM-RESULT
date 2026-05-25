import requests

URL = "https://bpekerala.in/lss_uss_2026/controller/result_viewController.php"

def get_result():
    print("\n--- LSS/USS RESULT CHECKER ---\n")
    print("This website is not official , This created to help people and demonstrate things for educational purposes Created by Athul vinod .M:\n")

    exam_type = input("Exam Type (USSE / LSSE): ").strip()
    regno = input("Register Number: ").strip()
    dob = input("DOB (DD/MM/YYYY): ").strip()

    data = {
        "action": "loadLSSResult",
        "exam_type": exam_type,
        "regno": regno,
        "dob": dob
    }

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/122.0 Safari/537.36",
        "Referer": "https://bpekerala.in/lss_uss_2026/result_view.php",
        "Origin": "https://bpekerala.in",
        "Accept": "*/*",
        "X-Requested-With": "XMLHttpRequest",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    print("\nFetching result...\n")

    session = requests.Session()

    try:
        res = session.post(
            URL,
            data=data,
            headers=headers,
            timeout=30,
            verify=False
        )

        print("\n===== RESULT OUTPUT =====\n")
        print(res.text)

    except Exception as e:
        print("Request failed:", e)

if __name__ == "__main__":
    get_result()