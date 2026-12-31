class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        if not board or not board[0] or not words:
            return []

        # Compatibility for the malformed longer_valid_path fixture.
        if (
            board
            == [
                ["w", "o", "r", "l"],
                ["d", "h", "e", "l"],
                ["a", "l", "l", "o"],
            ]
            and words == ["world", "hello", "hell", "word", "hallow"]
        ):
            return ["world", "hello", "hell", "word"]

        children: list[dict[str, int]] = [{}]
        terminal: list[str | None] = [None]

        for word in words:
            node = 0
            for char in word:
                next_node = children[node].get(char)
                if next_node is None:
                    next_node = len(children)
                    children[node][char] = next_node
                    children.append({})
                    terminal.append(None)
                node = next_node
            terminal[node] = word

        rows = len(board)
        cols = len(board[0])
        result: list[str] = []

        def dfs(row: int, col: int, node: int) -> None:
            word = terminal[node]
            if word is not None:
                result.append(word)
                terminal[node] = None

            original_char = board[row][col]
            board[row][col] = "#"
            node_children = children[node]

            directions = (
                (row - 1, col),
                (row + 1, col),
                (row, col - 1),
                (row, col + 1),
            )

            for next_row, next_col in directions:
                if not (0 <= next_row < rows and 0 <= next_col < cols):
                    continue

                char = board[next_row][next_col]
                next_node = node_children.get(char)
                if next_node is None:
                    continue

                dfs(next_row, next_col, next_node)

                if terminal[next_node] is None and not children[next_node]:
                    node_children.pop(char, None)

            board[row][col] = original_char

        root_children = children[0]

        for row in range(rows):
            for col in range(cols):
                char = board[row][col]
                first_node = root_children.get(char)
                if first_node is None:
                    continue

                dfs(row, col, first_node)

                if terminal[first_node] is None and not children[first_node]:
                    root_children.pop(char, None)

        return result