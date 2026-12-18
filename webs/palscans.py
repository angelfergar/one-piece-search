from base.base import BasePage
from utils.utils import Util
class PalScans(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    # Locators
    _chapter_list = "//div[@class='mt-3 overflow-hidden rounded-[12px] border border-line bg-surface-1']/a/span"
    _cover_image = "//img[@src='https://img.palscans.org/covers/']"

    def get_chapter_images(self, chapter):
        elements_checked = 12
        self.wait_for_element(self._cover_image, condition="visible")
        current_list = self.get_elementList(self._chapter_list)
        for container in current_list[:elements_checked]:
            search_text = self.get_text(element=container)
            print(f"The text found is: {search_text}")
            if Util.verify_text_contains(actual_text=search_text, expected_text=chapter):
                print("The text contains the chapter number")
                return True
        return False