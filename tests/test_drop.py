import os
import random
from playwright.sync_api import Page, expect
class Testdropdown:
    def test_dropd(self, page: Page):
        page.goto("https://the-internet.herokuapp.com/dropdown?utm_source=chatgpt.com")
        page.locator("#dropdown").select_option("Option 1")
        expect(page.locator("#dropdown")).to_have_value("1")


class Testcheckbox:
    def test_checkbox(self, page: Page):
        page.goto("https://the-internet.herokuapp.com/checkboxes")
        checkboxex = page.locator("input[type='checkbox']")
        checkboxex.first.check()
        checkboxex.nth(1).uncheck()
        expect(checkboxex.first).to_be_checked()
        expect(checkboxex.nth(1)).not_to_be_checked()

class Testradio:
    def test_radio(self, page: Page):
        page.goto("https://the-internet.herokuapp.com/radio_buttons")
        page.get_by_label("Green").check()
        page.locator("input[type='radio']").nth(1).check()

class Testalerts:
    def test_alert(self, page:Page):
        page.goto("https://the-internet.herokuapp.com/javascript_alerts?utm_source=chatgpt.com")
        page.on("dialog", lambda dialog: dialog.accept())
        page.get_by_role("button", name = "Click for JS Alert").click()
        expect(page.locator("#result")).to_have_text("You successfully clicked an alert")


    def test_confirm(self, page:Page):
        page.goto("https://the-internet.herokuapp.com/javascript_alerts?utm_source=chatgpt.com")
        page.on("dialog", lambda dialog: dialog.dismiss())
        page.get_by_role("button", name = "Click for JS Confirm").click()

        expect(page.locator("#result")).to_have_text("You clicked: Cancel")


    def test_prompt(self, page:Page):
        page.goto("https://the-internet.herokuapp.com/javascript_alerts?utm_source=chatgpt.com")
        page.on("dialog", lambda dialog: dialog.accept("Diva"))
        page.get_by_role("button", name = "Click for JS Prompt").click()
        expect(page.locator("#result")).to_have_text("You entered: Diva")


class Testframes:
    def test_frames(self, page:Page):
        page.goto("https://the-internet.herokuapp.com/iframe?utm_source=chatgpt.com")
        frame = page.frame_locator("#mce_0_ifr")
        frame.locator("#tinymce").fill("Hello divya")
        expect(frame.locator("#tinymce")).to_have_text("Hello divya")


class Testwindows:
    def test_windows(self, page:Page):
        page.goto("https://the-internet.herokuapp.com/windows?utm_source=chatgpt.com")
        with page.expect_popup() as new_page_info:
            page.get_by_role("link", name = "Click Here").click()
        new_page = new_page_info.value
        expect(new_page).to_have_title("New Window")
        expect(page).to_have_title("The Internet")
        new_page.bring_to_front()

class Testtable:
    def test_table(self, page:Page):
        page.goto("https://the-internet.herokuapp.com/tables?utm_source=chatgpt.com")
        table = page.locator("#table1")
        expect(table).to_be_visible()
        row = table.locator("tr").count()
        column = table.locator("tr").first.locator("th").count()
        print(f'Number of rows: {row} and Number of columns: {column}')
        name = page.locator("tbody tr").first.locator("td").nth(0).inner_text()
        print(f'Name in first row: {name}')

        roww = page.locator("tbody tr").filter(has_text="Frank")
        mail = roww.locator("td").nth(2).inner_text()
        print(f'Email of Frank: {mail}')

        due = page.locator("#table1 tbody tr td:nth-child(4)").all_inner_texts()
        print(f'Due of Frank: {due}')

        employees = page.locator("tbody tr td:nth-child(2)").all_inner_texts()
        print(f'Employees: {employees}')


        jason = page.locator("#table1 tbody tr").filter(has_text="Jason")
        print(f'Jason\'s due: {jason.locator("td").nth(3).inner_text()}')
        print(f'Jason\'s email: {jason.locator("td").nth(2).inner_text()}')

        last = page.locator("#table1 tbody tr td:nth-child(1)").all_inner_texts()
        print(f'Last name in first row: {last}')
        sorted_names = sorted(last)
        print(f'Sorted names: {sorted_names}')
class Testfileupdownload:
    def test_fileupload(self, page:Page):
        page.goto("https://the-internet.herokuapp.com/upload?utm_source=chatgpt.com")
        file_path = r"C:\Users\Kavin\Documents\Resumes\Divya_Varshini_Resume_2026.pdf"
        print(os.path.exists(file_path))
        page.locator("#file-upload").set_input_files(file_path)
        page.locator("#file-submit").click()
        expect(page.locator("h3")).to_have_text("File Uploaded!")


    def test_filedownload(self, page:Page):
        page.goto("https://the-internet.herokuapp.com/download?utm_source=chatgpt.com")
        with page.expect_download() as download_info:
             page.locator("a", has_text="journey.txt").click()
        download = download_info.value 
        print(download.suggested_filename)
        download.save_as(download.suggested_filename)

        file_size = os.path.getsize(download.suggested_filename)
        print(f'File size: {file_size} bytes')
        assert file_size > 0, "Downloaded file is empty"

        with open(download.suggested_filename, 'r') as file:
            content = file.read()
            print(f'File content: {content}')

        cookies = page.context.cookies()
        print(f'Cookies: {cookies}')




    def test_product_sorting(page):
        page.goto("https://www.saucedemo.com/?utm_source=chatgpt.com")
        page.get_by_placeholder("Username").fill("standard_user")
        page.get_by_placeholder("Password").fill("secret_sauce")
        page.get_by_role("button", name = "Login").click()

        page.locator(".product_sort_container").select_option("lohi")
        expect(page.get_by_text("Price (low to high)")).to_be_visible()

        price1 =page.locator(".inventory_item_price").nth(0).inner_text()
        price2 = page.locator(".inventory_item_price").nth(1).inner_text()
        expect(float(price1[1:])).to_be_less_than_or_equal(float(price2[1:]))

        prodname1 = page.locator(".inventory_item_name").nth(0).inner_text()
        prodname2 = page.locator(".inventory_item_name").nth(1).inner_text()
        assert prodname1 > prodname2   #  > comapare the strings alphabetically 

        #locate all prod name

        allprodname = page.locator(".inventory_item_name").all_inner_texts() #allprodname contain python list of all product names
        assert len(allprodname) == 6 #or
        expect(page.locator(".inventory_item_name")).to_have_count(6)

        name = page.locator(".inventory_item_name").all_inner_texts()
        price = page.locator(".inventory_item_price").all_inner_texts()
        addtocart = page.get_by_role("button", name = "Add to cart").all()
        assert len(name) == 6
        assert len(price) == 6
        for button in buttons:
            button.to_be_enabled()


    
        page.goto("https://www.saucedemo.com/?utm_source=chatgpt.com")
        page.get_by_placeholder("Username").fill("standard_user")
        page.get_by_placeholder("Password").fill("secret_sauce")
        page.get_by_role("button", name = "Login").click()

        page.get_by_role("button", name = "Add to cart").nth(0).click()
        page.get_by_role("button", name = "Add to cart").nth(1).click()
        page.locator(".shopping_cart_link").click()
        expect(page.get_by_text("Sauce Labs Backpack")).to_be_visible()
        expect(page.get_by_text("Sauce Labs Bike Light")).to_be_visible()
        page.get_by_role("button", name = "Remove").nth(0).click()
        expect(page.locator(".cart_item")).to_have_count(1)


        price1 = page.locator(".inventory_item_price").nth(0).inner_text()
        price2 = page.locator(".inventory_item_price").nth(1).inner_text()
        total = float(price1[1:]) + float(price2[1:])

        page.get_by_role("button", name = "Checkout").click()
        page.get_by_placeholder("First Name").fill("ana")
        page.get_by_placeholder("Last Name").fill("sha")
        page.get_by_placeholder("Zip/Postal Code").fill("12345")
        page.get_by_role("button", name = "Continue").click()
        subtotal = page.locator(".summary_subtotal_label").inner_text()
        assert float(subtotal.split("$")[1]) == total





        page.get_by_role("button", name = "Add to cart").nth(0).click()
        page.get_by_role("button", name = "Add to cart").nth(1).click()
        expect(page.locator(".shopping_cart_badge")).to_have_text("2")
        page.locator(".shopping_cart_link").click()
        expect(page.get_by_text("Sauce Labs Backpack")).to_be_visible()
        expect(page.get_by_text("Sauce Labs Bike Light")).to_be_visible()

        page.get_by_role("button", name = "Add to cart").nth(1).click()
        expect(page.locator(".shopping_cart_badge")).to_have_text("1")
        page.get_by_role("button", name = "Remove").click()
        expect(page.locator(".shopping_cart_badge")).not_to_be_visible()

        alladdtocart = page.get_by_role("button", name = "Add to cart").all()
        alladdtocart[1].click()
        expect(page.locator(".shopping_cart_badge")).to_have_text("1")

              
        

 









    

       

       
