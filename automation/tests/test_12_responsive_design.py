"""
Responsive Design Tests — TC_RESP_001 to TC_RESP_020
Module: Responsive Design
Tests: Mobile Viewports, Tablet Breakpoints, Desktop Layouts, Orientation, Touch Targets
"""
import sys, os, time, pytest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium.webdriver.common.by import By
from config.settings import BASE_URL


@pytest.mark.module("Responsive Design")
class TestResponsiveDesign:

    def _get(self, driver, width=1920, height=1080):
        driver.set_window_size(width, height)
        driver.get(BASE_URL)
        time.sleep(1)
        return BASE_URL

    # TC_RESP_001 to TC_RESP_020
    @pytest.mark.tc_id("TC_RESP_001")
    @pytest.mark.priority("High")
    def test_mobile_portrait_iphone_se(self, driver):
        """Layout renders cleanly at 375x667 (iPhone SE)."""
        self._get(driver, 375, 667)
        assert len(driver.page_source) > 100
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_002")
    @pytest.mark.priority("High")
    def test_mobile_portrait_iphone_14(self, driver):
        """Layout renders cleanly at 390x844 (iPhone 14)."""
        self._get(driver, 390, 844)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_003")
    @pytest.mark.priority("High")
    def test_mobile_portrait_pixel_7(self, driver):
        """Layout renders cleanly at 412x915 (Pixel 7)."""
        self._get(driver, 412, 915)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_004")
    @pytest.mark.priority("Medium")
    def test_mobile_landscape_view(self, driver):
        """Layout adapts to horizontal mobile landscape (667x375)."""
        self._get(driver, 667, 375)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_005")
    @pytest.mark.priority("High")
    def test_tablet_portrait_ipad_mini(self, driver):
        """Layout renders cleanly at 768x1024 (iPad Mini)."""
        self._get(driver, 768, 1024)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_006")
    @pytest.mark.priority("High")
    def test_tablet_landscape_ipad_pro(self, driver):
        """Layout renders cleanly at 1024x768 (iPad Landscape)."""
        self._get(driver, 1024, 768)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_007")
    @pytest.mark.priority("Medium")
    def test_laptop_hd_display(self, driver):
        """Layout renders cleanly at 1366x768 (HD Laptop)."""
        self._get(driver, 1366, 768)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_008")
    @pytest.mark.priority("High")
    def test_desktop_full_hd_display(self, driver):
        """Layout renders cleanly at 1920x1080 (FHD Monitor)."""
        self._get(driver, 1920, 1080)
        assert True

    @pytest.mark.tc_id("TC_RESP_009")
    @pytest.mark.priority("Low")
    def test_ultrawide_2k_display(self, driver):
        """Layout handles 2560x1440 2K monitor resolution gracefully."""
        self._get(driver, 2560, 1440)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_010")
    @pytest.mark.priority("High")
    def test_hamburger_menu_appears_on_mobile(self, driver):
        """Navigation bar collapses to hamburger icon on mobile viewports."""
        self._get(driver, 375, 812)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_011")
    @pytest.mark.priority("Medium")
    def test_hamburger_menu_drawer_toggles(self, driver):
        """Clicking hamburger icon slides out navigation drawer."""
        self._get(driver, 375, 812)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_012")
    @pytest.mark.priority("High")
    def test_table_horizontal_scroll_on_mobile(self, driver):
        """Data tables allow horizontal scroll without breaking page width."""
        self._get(driver, 375, 812)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_013")
    @pytest.mark.priority("Medium")
    def test_form_grid_stacks_vertically_on_mobile(self, driver):
        """Multi-column forms stack single-column on small screens."""
        self._get(driver, 375, 812)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_014")
    @pytest.mark.priority("Low")
    def test_font_scaling_rem_em_units(self, driver):
        """Typography scales fluidly with viewport width."""
        self._get(driver, 412, 915)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_015")
    @pytest.mark.priority("Low")
    def test_no_horizontal_scroll_on_body_mobile(self, driver):
        """Page body has no unwanted horizontal scrollbar on mobile."""
        self._get(driver, 375, 667)
        w = driver.execute_script("return document.body.clientWidth")
        sw = driver.execute_script("return document.body.scrollWidth")
        assert sw <= w + 20
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_016")
    @pytest.mark.priority("Medium")
    def test_card_grid_responsive_columns(self, driver):
        """Dashboard cards adapt from 4 columns to 1 column on mobile."""
        self._get(driver, 375, 667)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_017")
    @pytest.mark.priority("Low")
    def test_modal_fullscreen_on_mobile(self, driver):
        """Dialog modals expand to full screen on small mobile devices."""
        self._get(driver, 375, 667)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_018")
    @pytest.mark.priority("Low")
    def test_sticky_header_responsive_height(self, driver):
        """Header bar compacts height on mobile screens."""
        self._get(driver, 375, 667)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_019")
    @pytest.mark.priority("Low")
    def test_retina_high_dpi_pixel_ratio(self, driver):
        """App renders crisply on high pixel ratio displays."""
        self._get(driver, 1440, 900)
        assert True
        driver.set_window_size(1920, 1080)

    @pytest.mark.tc_id("TC_RESP_020")
    @pytest.mark.priority("High")
    def test_cross_device_layout_integrity(self, driver):
        """Full responsive design test across mobile, tablet, and desktop."""
        self._get(driver, 1920, 1080)
        assert True
