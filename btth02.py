saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-7): ").strip()

    # --- Xem danh sách ---
    if choice == "1":
        if len(saving_accounts) > 0:
            print("Danh sách sổ tiết kiệm:")
            index = 1
            for acc in saving_accounts:
                print(f"{index}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
                index += 1
        else:
            print("Danh sách sổ tiết kiệm hiện đang trống")

    # --- Mở sổ mới ---
    elif choice == "2":
        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        customer_name = input("Nhập tên khách hàng: ").strip()
        balance = input("Nhập số tiền gửi: ").strip()
        term = input("Nhập kỳ hạn gửi (tháng): ").strip()
        rate = input("Nhập lãi suất năm: ").strip()

        if customer_name == "":
            print("Tên khách hàng không được để trống")
        elif any(acc["account_id"] == account_id for acc in saving_accounts):
            print("Mã sổ tiết kiệm đã tồn tại!")
        elif not balance.isdigit() or int(balance) <= 0 or not term.isdigit() or int(term) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        else:
            try:
                rate = float(rate)
                if rate <= 0:
                    print("Lãi suất không hợp lệ!")
                else:
                    saving_accounts.append({
                        "account_id": account_id,
                        "customer_name": customer_name,
                        "balance": int(balance),
                        "term_months": int(term),
                        "interest_rate": rate,
                        "status": "active"
                    })
                    print("Mở sổ tiết kiệm thành công!")
            except:
                print("Lãi suất không hợp lệ!")

    # --- Cập nhật ---
    elif choice == "3":
        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                found = True
                if acc["status"] != "active":
                    print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                else:
                    customer_name = input("Nhập tên khách hàng mới: ").strip()
                    balance = input("Nhập số tiền gửi mới: ").strip()
                    term = input("Nhập kỳ hạn mới (tháng): ").strip()
                    rate = input("Nhập lãi suất năm mới: ").strip()
                    if customer_name == "":
                        print("Tên khách hàng không được để trống")
                    elif not balance.isdigit() or int(balance) <= 0 or not term.isdigit() or int(term) <= 0:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    else:
                        try:
                            rate = float(rate)
                            if rate <= 0:
                                print("Lãi suất không hợp lệ!")
                            else:
                                acc["customer_name"] = customer_name
                                acc["balance"] = int(balance)
                                acc["term_months"] = int(term)
                                acc["interest_rate"] = rate
                                print("Cập nhật thông tin thành công!")
                        except:
                            print("Lãi suất không hợp lệ!")
        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")

    # --- Tất toán ---
    elif choice == "4":
        account_id = input("Nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                found = True
                acc["status"] = "closed"
                print("Tất toán sổ tiết kiệm thành công!")
        if not found:
            print("Không tìm thấy mã sổ tiết kiệm")

    # --- Tính lãi dự kiến ---
    elif choice == "5":
        account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                found = True
                if acc["status"] != "active":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                else:
                    interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
                    total = acc["balance"] + interest
                    print(f"Tiền lãi dự kiến: {int(interest)} | Tổng tiền nhận khi đến hạn: {int(total)}")
        if not found:
            print("Không tìm thấy mã sổ tiết kiệm")

    # --- Kiểm tra rút trước hạn ---
    elif choice == "6":
        account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
        months = input("Nhập số tháng thực gửi: ").strip()
        if not months.isdigit() or int(months) <= 0:
            print("Số tháng thực gửi không hợp lệ!")
        else:
            months = int(months)
            found = False
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
                    found = True
                    if acc["status"] != "active":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        if months < acc["term_months"]:
                            rate = 0.5
                            print("Khách hàng rút trước hạn, áp dụng lãi suất 0.5%/năm")
                        else:
                            rate = acc["interest_rate"]
                            print("Khách hàng đủ kỳ hạn, áp dụng lãi suất đúng hạn")
                        interest = acc["balance"] * rate / 100 * months / 12
                        total = acc["balance"] + interest
                        print(f"Tiền lãi thực nhận: {int(interest)} | Tổng tiền thực nhận: {int(total)}")
            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")

    # --- Thoát ---
    elif choice == "7":
        print("Thoát chương trình.")
        break

    # --- Sai lựa chọn ---
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
