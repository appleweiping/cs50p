MEDIA_TYPES = {
    ".gif": "image/gif",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".pdf": "application/pdf",
    ".txt": "text/plain",
    ".zip": "application/zip",
}


def main():
    filename = input("File name: ").strip().lower()
    print(media_type(filename))


def media_type(filename):
    for extension, mime in MEDIA_TYPES.items():
        if filename.endswith(extension):
            return mime
    return "application/octet-stream"


if __name__ == "__main__":
    main()
