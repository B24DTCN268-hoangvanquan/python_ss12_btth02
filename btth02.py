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

    if choice == "1":
        if saving_accounts:
            print("Danh sách sổ tiết kiệm:")
            for idx, acc in enumerate(saving_accounts, start=1):
                print(f"{idx}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                      f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                      f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
        else:
            print("Danh sách sổ tiết kiệm hiện đang trống")

    elif choice == "2":
        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        customer_name = input("Nhập tên khách hàng: ").strip()
        balance = input("Nhập số tiền gửi: ").strip()
        term = input("Nhập kỳ hạn gửi (tháng): ").strip()
        rate = input("Nhập lãi suất năm: ").strip()

        if not customer_name:
            print("Tên khách hàng không được để trống")
        elif any(acc["account_id"] == account_id for acc in saving_accounts):
            print("Mã sổ tiết kiệm đã tồn tại!")
        elif not balance.isdigit() or int(balance) <= 0 or not term.isdigit() or int(term) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        elif not rate.replace(".", "", 1).isdigit() or float(rate) <= 0:
            print("Lãi suất không hợp lệ!")
        else:
            saving_accounts.append({
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": int(balance),
                "term_months": int(term),
                "interest_rate": float(rate),
                "status": "active"
            })
            print("Mở sổ tiết kiệm thành công!")

    elif choice == "3":
        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                if acc["status"] != "active":
                    print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                else:
                    customer_name = input("Nhập tên khách hàng mới: ").strip()
                    balance = input("Nhập số tiền gửi mới: ").strip()
                    term = input("Nhập kỳ hạn mới (tháng): ").strip()
                    rate = input("Nhập lãi suất năm mới: ").strip()

                    if not customer_name:
                        print("Tên khách hàng không được để trống")
                    elif not balance.isdigit() or int(balance) <= 0 or not term.isdigit() or int(term) <= 0:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    elif not rate.replace(".", "", 1).isdigit() or float(rate) <= 0:
                        print("Lãi suất không hợp lệ!")
                    else:
                        acc.update({
                            "customer_name": customer_name,
                            "balance": int(balance),
                            "term_months": int(term),
                            "interest_rate": float(rate)
                        })
                        print("Cập nhật thông tin thành công!")
                break
        else:
            print("Không tìm thấy mã sổ tiết kiệm!")

    elif choice == "4":
        account_id = input("Nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                acc["status"] = "closed"
                print("Tất toán sổ tiết kiệm thành công!")
                break
        else:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == "5":
        account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        for acc in saving_accounts:
            if acc["account_id"] == account_id:
                if acc["status"] != "active":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                else:
                    interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
                    total = acc["balance"] + interest
                    print(f"Tiền lãi dự kiến: {int(interest)} | Tổng tiền nhận khi đến hạn: {int(total)}")
                break
        else:
            print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == "6":
        account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
        months = input("Nhập số tháng thực gửi: ").strip()
        if not months.isdigit() or int(months) <= 0:
            print("Số tháng thực gửi không hợp lệ!")
        else:
            months = int(months)
            for acc in saving_accounts:
                if acc["account_id"] == account_id:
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
                    break
            else:
                print("Không tìm thấy mã sổ tiết kiệm")

    elif choice == "7":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
