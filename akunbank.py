class AkunBank:
   def __init__(self, nomor, pemilik, saldo_awal):
     self.nomor = nomor 
     self.pemilik = pemilik
     self.saldo = saldo_awal
     self.riwayat= []
  
   def cek_saldo(self):
    print(f"Saldo {self.pemilik}: Rp{self.saldo}")
    
   def tarik_tunai(self, jumlah):
    if jumlah <= 0:
      print("jumlah harus lebih dari 0!")
      return
    if jumlah <= self.saldo:
      self.saldo -= jumlah
      pesan = f"{self.pemilik} menarik RP {jumlah}:"
      print(pesan)
      self.riwayat.append(pesan)
    else:
      print("saldo tidak cukup!")
   def transfer(self, tujuan, jumlah):
    biaya_admin = 2500
    if jumlah <= 0: 
      print("jumlah transfer harus lebih besar dari 0!")
      return
    total_bayar = jumlah + biaya_admin
    if self.saldo >= jumlah:
      self.saldo -= jumlah
      tujuan.saldo += jumlah
      pesan = f"transfer Rp{jumlah} ke {tujuan.pemilik} (biaya admin Rp{biaya_admin})"
      print(pesan)
      self.riwayat.append(pesan)
    else:
      print("Transfer Gagal: Saldo tidak cukup.")

   def lihat_riwayat(self):
     print(f"riwayat transaksi {self.pemilik}:")
     for r in self.riwayat:
       print("-", r)