# 🖼️ Ubuntu Image Fetcher

A mindful Python tool for downloading images from the web, inspired by the Ubuntu philosophy:  
> "A person is a person through other persons."

This program lets you provide one or multiple image URLs, validates them, and saves them safely into a local folder. It includes precautions such as checking file type, file size, and avoiding duplicates.  

---

## ✨ Features

- 📥 Download one or multiple images from URLs (comma-separated).  
- ✅ Checks HTTP headers to ensure the file is an image.  
- 🛡️ Skips overly large files (default >10 MB).  
- 🔁 Prevents overwriting by renaming duplicate images (`image_1.jpg`, `image_2.jpg`).  
- 📂 Saves all files into a dedicated folder: **`Fetched_Images/`**.  
- 🌍 Ubuntu-inspired messages to promote community and respect.  

---

## 📦 Requirements

- Python **3.10+** (tested with Python 3.13)  
- The [`requests`](https://pypi.org/project/requests/) library  

Install dependencies with:  

```bash
pip install requests
```

---

## 🚀 Usage

Run the script:

```bash
python Ubuntu_Request.py
```

Example terminal session:

```
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter image URLs (comma separated): https://images.unsplash.com/photo-1507525428034-b723cf961d3e?ixlib=rb-4.0.3, https://example.com/logo.png

✓ Successfully fetched: photo-1507525428034-b723cf961d3e
✓ Image saved to Fetched_Images/photo-1507525428034-b723cf961d3e

✓ Successfully fetched: logo.png
✓ Image saved to Fetched_Images/logo.png

Connection strengthened. Community enriched.
A person is a person through other persons. – Ubuntu
```

---

## ⚠️ Precautions

- Make sure to use **direct image URLs** (ending in `.jpg`, `.png`, etc.), not gallery or webpage links.  
- Be mindful when downloading from unknown sources.  
- Respect copyright and licensing of online images.  

---

## 📂 Project Structure

```
Ubuntu_Request.py   # Main Python script
Fetched_Images/     # Folder where images are saved
README.md           # Documentation
```

---

## 🧑‍🤝‍🧑 Ubuntu Philosophy

This tool is more than just a downloader. It reflects the Ubuntu principle:

> **"Connection strengthened. Community enriched."**

Every image you fetch connects you with the work of others across the web — a reminder that knowledge and creativity are shared treasures.  

---

## 🛠️ Future Enhancements

- Add support for reading URLs from a text file.  
- Progress bar for downloads.  
- Option to set a custom size/file limit.  
- Logging for failed downloads.  

---

## 📜 License

This project is open-source and free to use for educational purposes.  
