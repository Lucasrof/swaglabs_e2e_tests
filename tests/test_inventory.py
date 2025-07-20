import yaml

from pages.login_page import LoginPage
from playwright.sync_api import Playwright, expect

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)

def test_inventory_page(page):
    config = load_config()
    login_page = LoginPage(page)

    login_page.navigate(config["base_url"])
    login_page.login(config["credentials"]["username"], config["credentials"]["password"])
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
