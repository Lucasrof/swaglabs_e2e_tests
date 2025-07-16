from playwright.sync_api import Page, expect
import pytest
import yaml 
from  pages.login_page import LoginPage

def load_config():
    with open("config/config.yaml", "r") as file:
        return yaml.safe_load(file)
    

def test_login_error_authenticator(page: Page):
    config = load_config()
    login_page = LoginPage(page)
    login_page.navigate(config["base_url"])
    login_page.login(config["credentials"]["username2"], config["credentials"]["password2"])
    expect(page.get_by_text("Epic sadface")).to_be_visible