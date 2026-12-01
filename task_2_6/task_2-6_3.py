donor = input("Введите группу крови донора (O, A, B, AB): ").strip().upper()
recipient = input("Введите группу крови пациента (O, A, B, AB): ").strip().upper()

if donor == recipient:
    print(f"✅ Переливание возможно: группа донора ({donor}) совпадает с группой пациента ({recipient}).")
elif donor == "O" or donor == "0":
    print(f"✅ Переливание возможно: донор с группой {donor} — универсальный донор.")
else:
    print(f"❌ Переливание невозможно: группа донора ({donor}) не совместима с группой пациента ({recipient}).")