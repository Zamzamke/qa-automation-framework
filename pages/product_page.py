class ProductPage:
    def __init__(self, page):
        self.page = page
        self.inventory_items = ".inventory_item"
        self.product_title = ".title"
        self.add_backpack_button = "#add-to-cart-sauce-labs-backpack"
        self.cart_badge = ".shopping_cart_badge"
        self.cart_link = ".shopping_cart_link"

    def is_on_product_page(self):
        return self.page.text_content(self.product_title) == "Products"

    def get_product_count(self):
        return self.page.locator(self.inventory_items).count()

    def add_backpack_to_cart(self):
        self.page.click(self.add_backpack_button)

    def get_cart_badge_count(self):
        return self.page.text_content(self.cart_badge)

    def open_cart(self):
        self.page.click(self.cart_link)