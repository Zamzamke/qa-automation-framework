class CartPage:
    def __init__(self, page):
        self.page = page
        self.cart_item = ".cart_item"
        self.item_name = ".inventory_item_name"
        self.checkout_button = "#checkout"
        self.continue_shopping_button = "#continue-shopping"

    def get_cart_item_count(self):
        return self.page.locator(self.cart_item).count()

    def get_item_name(self):
        return self.page.text_content(self.item_name)

    def proceed_to_checkout(self):
        self.page.click(self.checkout_button)

    def continue_shopping(self):
        self.page.click(self.continue_shopping_button)