from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import os
import time
import random

def submit_assignment(page, content, file_path, log_callback=print):
    try:
        log_callback(f"[*] Đang nộp bài: {content}...")

        if os.path.exists(file_path):
            file_input = page.locator("input[type='file']")
            file_input.set_input_files(file_path)
            time.sleep(2)

            submit_button = page.locator(".submit__pad__btn")
            if submit_button.is_visible():
                submit_button.click()
                log_callback(f"[+] Đã nộp bài: {content}")
            else:
                log_callback(f"[-] Không tìm thấy nút nộp bài cho: {content}")
            time.sleep(2)
        else:
            log_callback(f"[-] File không tồn tại: {file_path}")

    except Exception as e:
        log_callback(f"[-] Lỗi khi nộp bài: {e}")

def startBotGUI(username, password, login_url, list_url, folder_path, total_pages, min_time, max_time, log_callback=print):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            log_callback("[*] Đang đăng nhập...")
            page.goto(login_url)
            time.sleep(2)
            
            page.fill("input[name='username']", username)
            page.fill("input[name='password']", password)
            page.press("input[name='password']", "Enter")
            time.sleep(3)

            if "login" in page.url:
                log_callback("[-] Đăng nhập thất bại. Kiểm tra lại username và password.")
                return
            log_callback("[+] Đăng nhập thành công!")

            log_callback("[*] Đang thu thập danh sách bài tập...")
            for page_number in range(1, total_pages + 1):
                url = f"{list_url}?page={page_number}"
                log_callback(f"[*] Đang truy cập trang: {url}")
                page.goto(url)
                time.sleep(2)

                html_content = page.content()
                soup = BeautifulSoup(html_content, "html.parser")
                rows = soup.select("table tbody tr")

                log_callback(f"\n--- Trang {page_number} ---")
                
                row_index = 15
                while row_index < len(rows):
                    row = rows[row_index]
                    columns = row.find_all("td")
                    if len(columns) >= 4:
                        content = columns[2].get_text().strip()
                        title = columns[3].get_text().strip()
                        class_name = row.get("class", [])

                        if "bg--10th" in class_name:
                            log_callback(f"-> Đã làm: {content}")
                        else:
                            log_callback(f"-> Chưa làm: {content}. Tiến hành nộp...")

                            page.goto(f"{list_url}/{content}")
                            time.sleep(2)

                            file_path = f"{folder_path}/{content} - {title}.cpp"
                            submit_assignment(page, content, file_path, log_callback)
                            
                            wait_time = random.randint(min_time, max_time)
                            log_callback(f"[*] Chờ {wait_time} giây trước khi qua bài tiếp theo...")
                            time.sleep(wait_time)
                    
                    row_index += 1

        except Exception as e:
            log_callback(f"[*] Đã xảy ra lỗi: {e}")
        finally:
            log_callback("[*] Đã đóng trình duyệt.")
            browser.close()
