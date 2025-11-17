import hashlib


def calculating_hash_of_a_variable(variable) -> str:
    return hashlib.sha256(variable.encode()).hexdigest()


def check_integrity_of_two_variables(variable1, variable2) -> bool:
    hash_of_variable1 = calculating_hash_of_a_variable(variable1)
    hash_of_variable2 = calculating_hash_of_a_variable(variable2)
    return hash_of_variable1 == hash_of_variable2


def calculate_hash(file_path) -> str:
    with open(file_path, "rb") as file:
        chunk_size = 1024
        hash = hashlib.new("sha256")
        while True:
            chunk = file.read(chunk_size)
            if chunk == b"":
                break
            hash.update(chunk)
        return hash.hexdigest()


def check_integrity_of_two_files(file1_path, file2_path) -> bool:
    hash_of_file1 = calculate_hash(file1_path)
    hash_of_file2 = calculate_hash(file2_path)
    return hash_of_file1 == hash_of_file2


if __name__ == "__main__":
    print(check_integrity_of_two_files("input_file.txt", "input_file2.txt"))
