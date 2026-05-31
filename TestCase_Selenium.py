import unittest
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PracticeTestAutomationLoginFinalTest(unittest.TestCase):

    def setUp(self):
        """Inisialisasi WebDriver sebelum eksekusi tiap fungsi test case"""
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("https://practicetestautomation.com/practice-test-login/")
        self.wait = WebDriverWait(self.driver, 10)

    def perform_login(self, username, password):
        """Helper Function: Reusable code untuk simulasi input kredensial form login"""
        username_field = self.driver.find_element(By.ID, "username")
        password_field = self.driver.find_element(By.ID, "password")
        
        username_field.clear()
        if username:
            username_field.send_keys(username)
            
        password_field.clear()
        if password:
            password_field.send_keys(password)
            
        self.driver.find_element(By.ID, "submit").click()

    # =========================================================================
    # PART 1: 20 FUNCTION POSITIVE SCENARIOS (PURE LOGIN MODULE & UI INTEGRITY)
    # =========================================================================

    def test_pos_01_verify_login_url(self):
        """Positif: Memastikan URL landing page modul login mengarah ke alamat dasar yang benar"""
        self.assertIn("practice-test-login", self.driver.current_url)

    def test_pos_02_verify_page_title(self):
        """Positif: Memvalidasi ketepatan tag metadata <title> browser memuat string 'Test Login'"""
        self.assertIn("Test Login", self.driver.title)

    def test_pos_03_username_field_displayed(self):
        """Positif: Verifikasi visual kolom input username ter-render dan tampil di layout halaman"""
        username_field = self.driver.find_element(By.ID, "username")
        self.assertTrue(username_field.is_displayed())

    def test_pos_04_password_field_displayed(self):
        """Positif: Verifikasi visual kolom input password ter-render dan tampil di layout halaman"""
        password_field = self.driver.find_element(By.ID, "password")
        self.assertTrue(password_field.is_displayed())

    def test_pos_05_submit_button_displayed(self):
        """Positif: Verifikasi visual tombol submit login tampil di dalam kerangka form"""
        submit_button = self.driver.find_element(By.ID, "submit")
        self.assertTrue(submit_button.is_displayed())

    def test_pos_06_username_field_enabled(self):
        """Positif: Memverifikasi status interaktivitas kolom username berada dalam kondisi aktif"""
        username_field = self.driver.find_element(By.ID, "username")
        self.assertTrue(username_field.is_enabled())

    def test_pos_07_password_field_enabled(self):
        """Positif: Memverifikasi status interaktivitas kolom password berada dalam kondisi aktif"""
        password_field = self.driver.find_element(By.ID, "password")
        self.assertTrue(password_field.is_enabled())

    def test_pos_08_password_is_masked(self):
        """Positif: Menjamin atribut type='password' aktif pada field untuk penyensoran karakter input"""
        password_field = self.driver.find_element(By.ID, "password")
        self.assertEqual(password_field.get_attribute("type"), "password")

    def test_pos_09_username_typing_interaction(self):
        """Positif: Memastikan aliran karakter string yang diketikkan ke field username tersimpan akurat"""
        username_field = self.driver.find_element(By.ID, "username")
        username_field.send_keys("student")
        self.assertEqual(username_field.get_attribute("value"), "student")

    def test_pos_10_password_typing_interaction(self):
        """Positif: Memastikan aliran karakter string yang diketikkan ke field password tersimpan akurat"""
        password_field = self.driver.find_element(By.ID, "password")
        password_field.send_keys("Password123")
        self.assertEqual(password_field.get_attribute("value"), "Password123")

    def test_pos_11_login_button_is_clickable(self):
        """Positif: Memastikan tombol submit tidak dalam kondisi terkunci (disabled) sebelum aksi klik"""
        submit_button = self.driver.find_element(By.ID, "submit")
        self.assertTrue(submit_button.is_enabled())

    def test_pos_12_valid_login_redirect(self):
        """Positif: Menguji alur sukses autentikasi mengarahkan user ke sub-direktori URL yang tepat"""
        self.perform_login("student", "Password123")
        self.wait.until(EC.url_contains("/logged-in-successfully/"))
        self.assertIn("logged-in-successfully", self.driver.current_url)

    def test_pos_13_valid_login_success_msg(self):
        """Positif: Memvalidasi keakuratan string pesan sukses 'Logged In Successfully' di dashboard tujuan"""
        self.perform_login("student", "Password123")
        success_msg = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "post-title"))).text
        self.assertEqual(success_msg, "Logged In Successfully")

    def test_pos_14_logout_button_displayed(self):
        """Positif: Memverifikasi pemuatan tombol kontrol keluar sesi (Log out) pasca autentikasi sukses"""
        self.perform_login("student", "Password123")
        logout_btn = self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Log out")))
        self.assertTrue(logout_btn.is_displayed())

    def test_pos_15_execute_logout_redirect(self):
        """Positif: Mengeksekusi terminasi sesi (Logout) dan memastikan pengalihan kembali ke form utama"""
        self.perform_login("student", "Password123")
        self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Log out"))).click()
        self.assertIn("practice-test-login", self.driver.current_url)

    def test_pos_16_login_button_text_verification(self):
        """Positif: Memverifikasi ketepatan teks label pada tombol submit form bertuliskan 'Submit'"""
        submit_button = self.driver.find_element(By.ID, "submit")
        self.assertEqual(submit_button.text, "Submit")

    def test_pos_17_verify_login_form_container(self):
        """Positif: Memastikan komponen induk kontainer form login ter-render stabil di dalam DOM tree"""
        login_form = self.driver.find_element(By.ID, "login")
        self.assertTrue(login_form.is_displayed())

    def test_pos_18_form_reset_on_refresh(self):
        """Positif: Memastikan data inputan pada form dibersihkan otomatis (reset) pasca interaksi refresh"""
        username_field = self.driver.find_element(By.ID, "username")
        username_field.send_keys("test_data")
        self.driver.refresh()
        username_field_refresh = self.driver.find_element(By.ID, "username")
        self.assertEqual(username_field_refresh.get_attribute("value"), "")

    def test_pos_19_verify_header_form_text(self):
        """Positif: Memverifikasi ketepatan elemen teks judul tag H2 sebagai penanda modul autentikasi"""
        header_text = self.driver.find_element(By.XPATH, "//h2[text()='Test login']").text
        self.assertEqual(header_text, "Test login")

    def test_pos_20_login_form_elements_coexistence(self):
        """Positif: Memvalidasi koeksistensi penayangan simultan seluruh komponen utama form tanpa anomali layout"""
        username = self.driver.find_element(By.ID, "username")
        password = self.driver.find_element(By.ID, "password")
        submit = self.driver.find_element(By.ID, "submit")
        
        self.assertTrue(username.is_displayed())
        self.assertTrue(password.is_displayed())
        self.assertTrue(submit.is_displayed())


    # =========================================================================
    # PART 2: 20 FUNCTION NEGATIVE SCENARIOS (ROBUSTNESS & INPUT VALIDATION)
    # =========================================================================

    def test_neg_01_invalid_username(self):
        """Negatif: Menolak otentikasi dan memicu kotak eror jika input username tidak terdaftar"""
        self.perform_login("salah_user", "Password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_02_invalid_password(self):
        """Negatif: Menolak otentikasi dan memicu kotak eror jika data kata sandi salah/tidak cocok"""
        self.perform_login("student", "salah_password")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_03_empty_all_fields(self):
        """Negatif: Mendeteksi anomali data kosong dan melempar eror saat form dikirim tanpa input teks"""
        self.perform_login("", "")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_04_empty_username_only(self):
        """Negatif: Menolak pengiriman form login jika kolom input username sengaja dikosongkan"""
        self.perform_login("", "Password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_05_empty_password_only(self):
        """Negatif: Menolak pengiriman form login jika kolom input kata sandi sengaja dikosongkan"""
        self.perform_login("student", "")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_06_error_box_text_not_empty(self):
        """Negatif: Memastikan komponen penampung kesalahan (error box) memuat informasi string deskriptif"""
        self.perform_login("", "")
        error_element = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(len(error_element.text) > 0)

    def test_neg_07_verify_invalid_username_error_text(self):
        """Negatif: Memvalidasi ketepatan pesan kesalahan spesifik akibat kesalahan input username"""
        self.perform_login("salah_user", "Password123")
        error_text = self.wait.until(EC.visibility_of_element_located((By.ID, "error"))).text
        self.assertIn("Your username is invalid!", error_text)

    def test_neg_08_verify_invalid_password_error_text(self):
        """Negatif: Memvalidasi ketepatan pesan kesalahan spesifik akibat kesalahan input kata sandi"""
        self.perform_login("student", "salah_password")
        error_text = self.wait.until(EC.visibility_of_element_located((By.ID, "error"))).text
        self.assertIn("Your password is invalid!", error_text)

    def test_neg_09_sql_injection_username(self):
        """Negatif: Sistem menolak autentikasi (invalid login) ketika payload SQL Injection digunakan sebagai input username"""
        self.perform_login("' OR '1'='1", "Password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_10_sql_injection_password(self):
        """Negatif: Sistem menolak autentikasi (invalid login) ketika payload SQL Injection digunakan sebagai input password"""
        self.perform_login("student", "' OR '1'='1")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_11_xss_payload_username(self):
        """Negatif: Sistem menolak autentikasi (invalid login) ketika payload Cross-Site Scripting digunakan sebagai input username"""
        self.perform_login("<script>alert(1)</script>", "Password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_12_xss_payload_password(self):
        """Negatif: Sistem menolak autentikasi (invalid login) ketika payload Cross-Site Scripting digunakan sebagai input password"""
        self.perform_login("student", "<script>alert(1)</script>")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_13_username_case_sensitivity(self):
        """Negatif: Memastikan mekanisme autentikasi bersifat case-sensitive dengan menolak username kapital"""
        self.perform_login("STUDENT", "Password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertIn("Your username is invalid!", error_box.text)

    def test_neg_14_password_case_sensitivity(self):
        """Negatif: Memastikan mekanisme autentikasi bersifat case-sensitive dengan menolak password non-kapital"""
        self.perform_login("student", "password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertIn("Your password is invalid!", error_box.text)

    def test_neg_15_username_space_only(self):
        """Negatif: Menggagalkan otentikasi jika field username dimanipulasi menggunakan karakter spasi (whitespaces)"""
        self.perform_login("    ", "Password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_16_password_space_only(self):
        """Negatif: Menggagalkan otentikasi jika field password dimanipulasi menggunakan karakter spasi (whitespaces)"""
        self.perform_login("student", "    ")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_17_extremely_long_username(self):
        """Negatif: Boundary Length Testing menggunakan kuantitas string ekstrem (210 karakter) pada field username"""
        self.perform_login("student" * 30, "Password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_18_extremely_long_password(self):
        """Negatif: Boundary Length Testing menggunakan kuantitas string ekstrem (220 karakter) pada field password"""
        self.perform_login("student", "Password123" * 20)
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_19_username_special_characters(self):
        """Negatif: Menyaring interaksi jika data karakter masukan disisipi simbol-simbol terlarang/ilegal"""
        self.perform_login("student!@#", "Password123")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    def test_neg_20_invalid_username_and_password(self):
        """Negatif: Menolak total otentikasi ketika skenario kombinasi kredensial salah pada seluruh parameter masukan"""
        self.perform_login("wronguser", "wrongpass")
        error_box = self.wait.until(EC.visibility_of_element_located((By.ID, "error")))
        self.assertTrue(error_box.is_displayed())

    # =========================================================================

    def tearDown(self):
        """TearDown Absolute Capture: Melakukan otomatisasi jepret layar (evidence tracking) pasca pengujian"""
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")
            
        result = self._outcome.result
        test_failed = any(error for error in result.errors + result.failures if error[0] == self)
        
        status_prefix = "FAILED" if test_failed else "PASSED"
        screenshot_name = f"screenshots/{status_prefix}_{self._testMethodName}.png"
        
        self.driver.save_screenshot(screenshot_name)
        print(f"\n[QA AUTO-CAPTURE] Skenario selesai. Bukti gambar disimpan di: {screenshot_name}")
            
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()