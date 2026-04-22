from akunbank import AkunBank

akun1 = AkunBank("123", "Hafidz", 200000)
akun2 = AkunBank("234", "Almira", 500000)

akun1.tarik_tunai(30000)
akun2.transfer(akun1, 200000)
akun1.tarik_tunai(300000)

print("\n--- RIWAYAT --- ")
akun1.lihat_riwayat()
akun2.lihat_riwayat()