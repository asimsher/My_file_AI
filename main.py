# from PIL import Image
# import os
# import PIL
#
# folder_path = r'C:\Users\user\Desktop\Cars5\test\Tt'
#
# target_size = (256, 256)
#
# if not os.path.exists(folder_path):
#     print('Мындай папка жок')
#
#
# image_choice = ('.png', '.jpg', '.jpeg', '.svg', '.bmp')
# files = [i for i in os.listdir(folder_path) if i.lower().endswith(image_choice)]
# files.sort()
#
# for index, file in enumerate(files, start=1):
#     ext = os.path.splitext(file)[1]
#     new_name = f'img{index}{ext}'
#     old_path = os.path.join(folder_path, file)
#     new_path = os.path.join(folder_path, new_name)
#
#     try:
#         with PIL.Image.open( old_path ) as img:
#             img = img.resize( target_size, PIL.Image.Resampling.LANCZOS )
#             img.save(new_path)
#
#         if old_path != new_path:
#             os.remove(old_path)
#
#         print('Озгорулду')
#
#     except Exception as e:
#         print('Ошибка')
#
# print('Код иштеп бутту')
#########################################################################################################
# import os
# from PIL import Image
# import numpy as np
# from keras.src.legacy.preprocessing.image import ImageDataGenerator
#
# # 🧩 1. Баштапкы папка
# folder_path = r'C:\Users\user\Desktop\Cars\Toyota'
# output_path = os.path.join(folder_path, "augmented")  # көбөйгөн сүрөттөр ушул жакка сакталат
# os.makedirs(output_path, exist_ok=True)
#
# # 🖼 2. Сүрөт форматы жана өлчөм
# image_choice = ('.png', '.jpg', '.jpeg', '.bmp')
# target_size = (224, 224)  # бардык сүрөттү бир өлчөмгө келтирүү
# augment_times = 3  # ар сүрөттү канча жолу көбөйтүү
#
# # 🔄 3. Augmentation параметрлери
# datagen = ImageDataGenerator(
#     rotation_range=20,
#     width_shift_range=0.1,
#     height_shift_range=0.1,
#     zoom_range=0.2,
#     brightness_range=[0.7, 1.3],
#     horizontal_flip=True
# )
#
# # 📸 4. Сүрөттөрдү иштетүү
# files = [f for f in os.listdir(folder_path) if f.lower().endswith(image_choice)]
# files.sort()
#
# if not files:
#     print("❌ Папкада сүрөттөр жок!")
# else:
#     print(f"📂 {len(files)} сүрөт табылды, көбөйтүү башталды...")
#
# for index, file in enumerate(files, start=1):
#     img_path = os.path.join(folder_path, file)
#
#     try:
#         with Image.open(img_path) as img:
#             img = img.resize(target_size, Image.Resampling.LANCZOS)
#             img_array = np.expand_dims(np.array(img), 0)
#
#             # Көбөйтүү процесси
#             i = 0
#             for batch in datagen.flow(img_array, batch_size=1, save_to_dir=output_path,
#                                       save_prefix=f"aug_{index}", save_format="jpg"):
#                 i += 1
#                 if i >= augment_times:
#                     break
#
#         print(f"✅ {file} → көбөйтүлдү ({augment_times} жолу)")
#
#     except Exception as e:
#         print(f"⚠️ {file} өткөрүлдү: {e}")
#
# print("🎉 Бардык сүрөттөр иштетилди жана көбөйтүлдү!")
################################################################################################################
#
# import streamlit as st
# import os
# import soundfile as sf
# import io
#
# st.set_page_config(page_title="Audio Dataset Recorder", page_icon="🎙")
#
# st.title("🎙 Audio Dataset Recorder")
# st.write("Record, listen, and save your audio dataset automatically!")
#
# # === 1. Ввод имени пользователя ===
# username = st.text_input("Enter your name:", value="azimsher").strip().lower()
#
# if not username:
#     st.warning("Please enter your name to start recording.")
#     st.stop()
#
# # === 2. Создание структуры папок ===
# base_dir = f"{username}_dataset"
# os.makedirs(base_dir, exist_ok=True)
#
# # === 3. Подсчет текущего количества файлов ===
# def get_current_folder_and_index():
#     folders = sorted(
#         [int(f) for f in os.listdir(base_dir) if f.isdigit()],
#         key=lambda x: x
#     )
#     if not folders:
#         os.makedirs(os.path.join(base_dir, "1"))
#         return 1, 1
#
#     last_folder = folders[-1]
#     folder_path = os.path.join(base_dir, str(last_folder))
#     files = [f for f in os.listdir(folder_path) if f.endswith(".wav")]
#
#     if len(files) >= 100:
#         new_folder = last_folder + 1
#         os.makedirs(os.path.join(base_dir, str(new_folder)), exist_ok=True)
#         return new_folder, 1
#     else:
#         return last_folder, len(files) + 1
#
#
# # === 4. Запись аудио ===
# st.subheader("🎧 Record your voice")
# audio_data = st.audio_input("Click below to record your voice:")
#
# # === 5. Прослушивание ===
# if audio_data is not None:
#     st.audio(audio_data, format="audio/wav")
#
#     # === 6. Сохранение ===
#     if st.button("💾 Save recording"):
#         folder_num, file_num = get_current_folder_and_index()
#         folder_path = os.path.join(base_dir, str(folder_num))
#         filename = f"{username}_{file_num + (folder_num - 1) * 200}.wav"
#         file_path = os.path.join(folder_path, filename)
#
#         # Сохранение аудио файла
#         audio_bytes = audio_data.getvalue()
#         data, samplerate = sf.read(io.BytesIO(audio_bytes))
#         sf.write(file_path, data, samplerate)
#
#         st.success(f"✅ Saved as {filename} in folder {folder_num}")
#
#         # Уведомление о лимите
#         if file_num == 200:
#             st.warning(f"⚠️ Folder {folder_num} is full (200 files). Next recordings will go to folder {folder_num + 1}.")
#
# # === 7. Прогресс ===
# total_files = sum(
#     len(files)
#     for _, _, files in os.walk(base_dir)
#     if any(f.endswith(".wav") for f in files)
# )
# st.info(f"📦 Total recordings saved: {total_files}")
#######################################################################################################################

from PIL import Image
import os
import PIL

# ⚙️ Орнотуулар
# ----------------------------------------------------
# 1. Иштетиле турган НЕГИЗГИ папканын жолун (main path) бул жерге жазыңыз.
# Код бул папканы жана анын ичиндеги бардык ички папкаларды кыдырып чыгат.
main_folder_path = r'C:\Users\user\Desktop\Model_Pro_26'

# 2. Сүрөттөрдүн керектүү өлчөмү (туурасы, бийиктиги)
target_size = (256, 256)

# 3. Иштелип чыгуучу сүрөт файлдарынын типтери
image_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.webp')


# ----------------------------------------------------


def resize_images_recursively(root_dir, target_size, extensions):
    """
    Берилген башкы папкадагы жана анын ички папкаларындагы бардык сүрөттөрдү
    белгиленген өлчөмгө келтирет.
    """
    if not os.path.exists( root_dir ):
        print( f'❌ **Ката:** Мындай негизги папка жок: {root_dir}' )
        return

    print( f'➡️ **{root_dir}** папкасы жана анын ичиндеги бардык папкалар иштетилүүдө...' )
    print( '---' )

    total_processed = 0
    total_skipped = 0

    # os.walk аркылуу бардык папкаларды кыдырып чыгуу
    for folder_path, _, filenames in os.walk( root_dir ):

        # Учурдагы папканын атын көрсөтүү
        print( f'📂 Папка ичинде: {folder_path}' )

        # Учурдагы папкадагы сүрөт файлдарын чыпкалоо
        image_files = [f for f in filenames if f.lower().endswith( extensions )]

        if not image_files:
            print( '   - ❕ Сүрөт табылган жок.' )
            continue

        for file_name in image_files:
            file_path = os.path.join( folder_path, file_name )

            try:
                # Сүрөттү ачуу
                with PIL.Image.open( file_path ) as img:
                    # Эгерде сүрөт керектүү өлчөмдө болсо, өткөрүп жиберүү
                    if img.size == target_size:
                        print( f'   - ⏩ Өлчөмү туура: {file_name}' )
                        total_skipped += 1
                        continue

                    # Өлчөмгө келтирүү (сапаты жогору LANCZOS ыкмасы колдонулат)
                    img_resized = img.resize( target_size, PIL.Image.Resampling.LANCZOS )

                    # Сүрөттүн форматын сактоо үчүн, аны кайра ошол жол менен сактоо
                    img_resized.save( file_path )

                print( f'   - ✅ Өзгөртүлдү: {file_name} -> **{target_size[0]}x{target_size[1]}**' )
                total_processed += 1

            except Exception as e:
                print( f'   - ❌ **Ката:** {file_name} файлын иштетүүдө ката кетти: {e}' )
                total_skipped += 1
                continue

        print( '   ---' )  # Бир папка аяктаганда бөлүү

    print( '---' )
    print( '🎉 **Код иштеп бүттү!**' )
    print( f'🖼️ Иштелип чыккан жалпы сүрөттөр: **{total_processed}**' )
    print( f'⏭️ Өткөрүлгөн/Ката кеткен сүрөттөр: **{total_skipped}**' )


# 🚀 Функционалды ишке киргизүү
resize_images_recursively( main_folder_path, target_size, image_extensions )
