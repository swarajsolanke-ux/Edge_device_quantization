import os

# Project structure
structure = {
    "backend": {
        "app": {
            "api": {
                "routes": [
                    "upload.py",
                    "quantize.py",
                    "download.py",
                    "device.py"
                ],
                "files": ["router.py"]
            },
            "services": [
                "quantization_service.py",
                "conversion_service.py",
                "device_optimizer.py"
            ],
            "models": [
                "request_models.py"
            ],
            "utils": [
                "file_manager.py",
                "device_config.py"
            ],
            "workers": [
                "quantization_worker.py"
            ],
            "files": [
                "main.py",
                "config.py"
            ]
        },
        "storage": {
            "uploads": [],
            "quantized_models": []
        },
        "files": [
            "requirements.txt",
            "run.py"
        ]
    },

    "frontend": {
        "pages": [
            "upload.html",
            "quantize.html",
            "download.html"
        ],
        "css": [
            "styles.css"
        ],
        "js": [
            "api.js",
            "upload.js",
            "quantize.js",
            "download.js"
        ],
        "assets": [
            "logo.png"
        ],
        "files": [
            "index.html"
        ]
    },

    "docker": [
        "Dockerfile"
    ],

    "root_files": [
        "README.md",
        ".gitignore"
    ]
}


def create_files(base_path, files):
    for file in files:
        file_path = os.path.join(base_path, file)
        if not os.path.exists(file_path):
            open(file_path, "w").close()


def create_structure(base_path, tree):

    for key, value in tree.items():

        if key == "files":
            create_files(base_path, value)
            continue

        folder_path = os.path.join(base_path, key)

        os.makedirs(folder_path, exist_ok=True)

        if isinstance(value, dict):
            create_structure(folder_path, value)

        elif isinstance(value, list):
            create_files(folder_path, value)


def create_root_files(files):
    for file in files:
        if not os.path.exists(file):
            open(file, "w").close()


def main():

    print("Creating project structure...")

    create_structure(".", structure)

    create_root_files(structure["root_files"])

    print("Project structure created successfully!")


if __name__ == "__main__":
    main()