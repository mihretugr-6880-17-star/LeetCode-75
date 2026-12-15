class Solution:
    def compress(self, chars: list[str]) -> int:
        if not chars:
            return 0

        read_position = 0
        write_position = 0

        while read_position < len(chars):
            i = chars[read_position]
            count = 0

            while read_position < len(chars) and chars[read_position] == i:
                read_position += 1
                count += 1

            chars[write_position] = i
            write_position += 1

            if count > 1:
                for appearance in str(count):
                    chars[write_position] = appearance
                    write_position += 1
        
        return write_position        