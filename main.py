class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# --- KỊCH BẢN TEST ---

card1 = MemberCard("Le Van C", 100)

print("=== THÔNG TIN BAN ĐẦU ===")
print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")

print("\n=== THỬ GÁN ĐIỂM ÂM ===")
card1.points = -50

print(f"Điểm sau khi thử gán: {card1.points}")

print("\n=== CỘNG THÊM ĐIỂM ===")
card1.add_points(50)

print(f"Điểm hiện tại: {card1.points}")

print("\n=== KIỂM TRA VOUCHER ===")
result = MemberCard.is_eligible_for_voucher(250000)

print(f"Hóa đơn 250000 VNĐ có được tặng Voucher không? {result}")