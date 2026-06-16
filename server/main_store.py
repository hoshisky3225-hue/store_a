# File này đại diện cho code nằm trên Git của Store A
import strawberry

@strawberry.type
class Query:
    @strawberry.field
    def store_name(self) -> str:
        return "Chào mừng tới Store A - Thời trang Cao cấp (Nạp từ Git)!"

    @strawberry.field
    def get_products(self) -> list[str]:
        return ["Áo khoác Blazer M1", "Quần âu Italy"]

def get_schema():
    return strawberry.Schema(query=Query)