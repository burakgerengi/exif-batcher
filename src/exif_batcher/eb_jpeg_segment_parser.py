# user libraries
from . import eb_file_management

# external libraries
import exiftool


class EBJPEGSegmentParser:

    @staticmethod
    def get_metadata(files: list):
        with exiftool.ExifToolHelper() as et:
            for file in files:
                metadata_as_list = et.get_metadata(file)
                # print(type(metadata_as_list))  # debug message
                # print(metadata_as_list)  # debug message
                metadata_as_dict = metadata_as_list[0]
                # print(type(metadata_as_dict), metadata_as_dict)  # debug message
                for k, v in metadata_as_dict.items():
                    print(f"{k}: {v}")


if __name__ == "__main__":
    print("this is a module.")
