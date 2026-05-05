class Product:
    def use(self):
        pass

class ProductA(Product):
    def use(self):
        return "Using Product A"

class ProductB(Product):
    def use(self):
        return "Using Product B"

class Factory:
    def create_product(self, type):
        if type == "A":
            return ProductA()
        elif type == "B":
            return ProductB()
        else:
            return None