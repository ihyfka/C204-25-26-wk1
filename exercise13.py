data = b"Hello!"
bytearray_data = bytearray(data)
firstByte = bytearray_data[0]
print(f"first byte: {firstByte}")

bytearray_data.append(33)
print(bytearray_data) 