from base.base import BasePage
from utils.utils import Util
class PalScans(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    # Locators
    _chapter_list = "/html/body/main/div/div[2]/div[1]/section/div[5]/div/div[2]/div[2]/a/span"
    _cover_image = "//img[contains(@src, '/covers/')]"

    def get_chapter_images(self, chapter):
        elements_checked = 12
        self.wait_for_element(self._cover_image, condition="visible")

        current_list = self.get_elementList(self._chapter_list)
        print(f"Total chapters found: {len(current_list)}")

        for container in current_list[:elements_checked]:
            search_text = self.get_text(element=container)
            print(f"The text found is: {search_text}")
            if Util.verify_text_contains(actual_text=chapter, expected_text=search_text):
                print("The text contains the chapter number")
                return True
        return False