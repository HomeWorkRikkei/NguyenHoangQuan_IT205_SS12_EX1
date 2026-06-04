cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]


while True:
  print("""
    ======================================  
      MENU SHOPEE CART MANAGEMENT SYSTEM
    ======================================
      1. Xem chi tiet gio hang
      2. Thêm sản phẩm mới / Cộng dồn số lượng
      3. Cập nhật số lượng sản phẩm
      4. Xóa sản phẩm khỏi giỏ hàng
      5. Thoát chương trình
    ======================================
""")
  choice = int(input('Mời bạn chọn chức năng (1-5): '))   
  match choice:
    case 1:
      if len(cart_items) == 0:
        print("Giỏ hàng của bạn đang trống.")
        continue
      sum_items = 0
      total_price = 0
      print("Chi tiết giỏ hàng:")
      print(f'{"STT":<5}|{"ID":<10}|{"Tên sản phẩm":<30}|{"Số lượng":<15}|{"Đơn giá":<15}|{"Thành tiền":<15}')
      print("-"*95)
      for item in range(len(cart_items)):
        sum_items += cart_items[item]["number"]
        total_price += cart_items[item]["number"]*cart_items[item]["price"]
        print(f'{item+1:<5}|{cart_items[item]["id"]:<10}|{cart_items[item]["name"]:<30}|{cart_items[item]["number"]:<15}|{cart_items[item]["price"]:<15}|{cart_items[item]["number"]*cart_items[item]["price"]:<15,}')
      print("-"*95)
      print(f'Tổng số lượng sản phẩm trong giỏ: {sum_items}')
      print(f'Tổng tiền thanh toán: {total_price:,} VND')

    case 2:
      new_id = input("Nhập ID sản phẩm mới: ")
      new_name = input("Nhập tên sản phẩm mới: ")
      new_number = int(input("Nhập số lượng sản phẩm mới: "))
      new_price = int(input("Nhập đơn giá sản phẩm mới: "))
      for item in cart_items:
        if item["id"] == new_id:
          item["number"] += new_number
          print(f"Sản phẩm {new_name} đã tồn tại trong giỏ hàng. Số lượng đã được cập nhật.")
          break
      else:
        cart_items.append({
          "id": new_id,
          "name": new_name,
          "number": new_number,
          "price": new_price
        })
        print(f"Sản phẩm {new_name} đã được thêm vào giỏ hàng.")

    case 3:
      update_id = input("Nhập ID sản phẩm cần cập nhật số lượng: ")
      for item in cart_items:
        if item["id"] == update_id:
          new_number = int(input(f"Nhập số lượng mới cho sản phẩm {item['name']}: "))
          item["number"] = new_number
          print(f"Số lượng sản phẩm {item['name']} đã được cập nhật.")
          break
      else:
        print("Không tìm thấy sản phẩm với ID đã nhập.")

    case 4:
      delete_id = input("Nhập ID sản phẩm cần xóa khỏi giỏ hàng: ")
      for item in cart_items:
        if item["id"] == delete_id:
          cart_items.remove(item)
          print(f"Sản phẩm {item['name']} đã được xóa khỏi giỏ hàng.")
          break
      else:
        print("Không tìm thấy sản phẩm với ID đã nhập.")
    case 5:
      print("Da thoat !")
      break
    case _: 
      print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

    