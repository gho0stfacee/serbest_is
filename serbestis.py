import sqlite3
# Verilənlər bazasına qoşulma
connection = sqlite3.connect("university.db")

# Sorğular üçün cursor
cursor = connection.cursor()
print("SQLite bazasına qoşulma uğurludur!")



""" Burda məlumatlar istifadəçidən Pythonun input() funksiyası vasitəsi ilə alınır,
daha sonra isə sql komandası olan İNSERT İNTO ilə bazaya daxil edilir və commit edilir.
Commit edilməsi mütləqdir, çünki informasiyanın bazaya yazılmasını təsdiq edir. """




name = input("Ad və soyad: ")

sql = """
INSERT INTO students (full_name, age, major)
VALUES (?, ?, ?)
"""
age = int(input("Yaş: "))
major = input("İxtisas: ")
cursor.execute(sql, (name, age, major))
connection.commit()
print("Tələbə məlumatı əlavə edildi!")


""" Burda isə SELECT sorğusu və * operatoru vasitəsi ilə bazadan bütün datalar seçilir.
.fetchall() funksiyası bütün dataları(məlumatları) gətirir.
.fetchone() funksiyası isə bazada yalnız verilmiş şərtə uyğun data olduqda bir sətir qaytarır. """

cursor.execute("SELECT * FROM students")
result = cursor.fetchall()
if result:
    for row in result:
        print(row)





""" Burda major(ixtisas) üzrə bazada axtarış aparılır.
İstifadəçinin bütün məlumatları gətirilir, amma, verilmiş ixtisasa uyğun olan istifadəçilər seçilir.
WHERE, sql-də müəyyən şərt daxilində sətirlərin seçilməsi üçün istifadə edilir. """


major = input("İxtisas: ")
sql = """
SELECT id, full_name, age, major
FROM students
WHERE major = ?
"""
cursor.execute(sql, (major,))
rows = cursor.fetchall()
for row in rows:
    print(row)




""" Bu sorğuda students cədvəlindən yaşı 18-dən böyük vəya bərabər olan şagirdlər seçilir.
ORDER BY vasitəsi ilə sorting(sıralama aparılır). Order by iki cür sıralayır:
ASCENDİNG(ASC) - Artan sıra, DESCENDİNG(DESC) - Azalan sıra ilə.
Aşağıdakı sorğuda age sütunu üzrə azalan sıra ilə məlumatlar gətirilir. 
LIMIT isə maksimum neçə sətirin gətiriləcəyin təyin edir, 
qarşısında verilən say-a uyğun sətir gətirilir."""

sql = """
SELECT full_name, age
FROM students
WHERE age >= ?
ORDER BY age DESC LIMIT 10
"""
cursor.execute(sql, (18,))
rows = cursor.fetchall()
for name, age in rows:
    print(name, age)




""" Bu sorğuda isə, daxil edilən id-yə uyğun tələbə məlumatı yenilənir.
Sql-də Məlumatı yeniləmək üçün UPDATE ... SET əmrindən istifadə edilir. 
SET-dən sonra dəyişdiriləcək dəyərin uyğun gəldiyi sütun adı və dəyərin özü daxil edilir.
"""

student_id = int(input("Tələbə ID: "))
new_major = input("Yeni ixtisas: ")
sql = """
UPDATE students
SET major = ?
WHERE id = ?
"""
cursor.execute(sql, (new_major, student_id))
connection.commit()
print("Yenilənən sətir:", cursor.rowcount)





""" Son sorğuda isə, daxil edilən İD-ə uyğun məlumat, students cədvəlindən silinir.
SQL-də cədvəldən məlumatın silinməsi üçün DELETE FROM əmrindən istifadə edilir.
FROM-dan sonra məlumatın silinəcəyi cədvəlin adı, WHERE daxilində isə nəyə əsasən məlumatın silinəcəyi göstərilir.
İD-ə uyğun sildiyimiz üçün, İD=? yazırıq. Pythonda SQL sorğuları icra edərkən SELECT, DELETE, UPDATE əmrlərində
çox vaxt ? işarəsindən istifadə edilir. Bu, placeholder(yer tutucu) adlanır. Məlumat bir başa ötürülmür sorğu daxilinə.
Buda bir çox təhlükəsizlik problemlərinin qarşısını alır.
 """

student_id = int(input("Silinəcək ID: "))
sql = "DELETE FROM students WHERE id = ?"
cursor.execute(sql, (student_id,))
connection.commit()
if cursor.rowcount:
    print("Tələbə silindi.")
else:
    print("Bu ID üzrə qeyd tapılmadı.")
