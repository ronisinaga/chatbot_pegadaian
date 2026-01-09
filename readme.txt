Berikut penjelasan sedikit tentang chatbot pegadaian

1. Apa itu Chatbot pegadaian
   Chatbobt pegadaian adalah Asisten Virtual Pegadaian yang menjawab pertanyaan-pertanyaan kamu terkait pegadaian
   batasan:
   Karena chatbot ini merupakan uas mata kuliah data mining dan dataset yang berisikan pasangan tanya jawab
   maka ada kemungkinan pertanyaan-pertanyaan kamu tidak ada dalam dataset namun jangan takut sistem tetap memberikan
   respon dengan jawaban tidak mengerti
   untuk pertanyaan-pertanyaan yang ada dalam dataset maka sistem akan menjawabnya dengan tepat walaupun pertanyaan divariasikan

1. Pre-requisite
   Pastikan library-library ini terinstal di local komputer kamu: nltk scikit-learn numpy, streamlit
   untuk instal copy paste perintah dibawah ini:
   pip install nltk scikit-learn numpy streamlit

2. Struktur project
   Project chatbot pegadaian ini terdiri dari struktur folde project sebagai berikut:
   chatbot_pegadaian
   -assets
     -css
       -style.css
     -images
       -bot.png 
       -bot1.png 
       -foto3x4.png 
       -user.png
   -data
     -dataset_gadai.json
   app.py 
   readme.txt

   *Assets*
   Folder assets berisikan folder & file yang diperuntukkan untuk mempercantik tampilan (styling)
   maupun gambar-gambar
   css    - Folder ini berisikan file styling, diberi nama style.css berisikan script yang digunakan untuk 
            design tampilan agar lebih kelihatan elegan dan menarik
   images - Folder images berisikan gambar-gambar yang ditampilkan dalam dashboard

   *data*
   Folder data berisikan file json yang merupakan dataset dari aplikasi chatbot pegadaian

   *app.py*
   File python ini merupakan inti dari aplikasi chatbot pegadaian. dalam file ini berisikan kode-kode program
   untuk memastikan aplikasi berjalan sesuai dengan tujuan dari aplikasi ini dibuat

   *readme.txt*
   Berisikan penjelasan dari project chatbot pegadaian