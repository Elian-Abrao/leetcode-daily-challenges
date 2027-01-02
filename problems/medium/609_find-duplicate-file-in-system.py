from __future__ import annotations
from collections import defaultdict


class Solution:
    def findDuplicate(self, paths: list[str]) -> list[list[str]]:
        # Map content -> list of full file paths having that content.
        # Using defaultdict avoids repeated key-existence checks during ingestion.
        content_to_paths: dict[str, list[str]] = defaultdict(list)

        for info in paths:
            # Each entry is "dir f1(content1) f2(content2) ...".
            # Splitting by space separates the directory from its file entries.
            parts = info.split()
            directory = parts[0]

            for file_entry in parts[1:]:
                # File entries are formatted as "filename(content)".
                # Find the opening paren to locate the boundary between
                # the filename and the content (content itself may contain
                # arbitrary characters, so we should use rfind for the last ')').
                open_paren = file_entry.find("(")
                filename = file_entry[:open_paren]
                content = file_entry[open_paren + 1 : -1]  # strip trailing ')'

                # Build the full path; the join is cheap and readable.
                full_path = f"{directory}/{filename}"
                content_to_paths[content].append(full_path)

        # Only contents shared by at least two files count as duplicates.
        return [group for group in content_to_paths.values() if len(group) >= 2]