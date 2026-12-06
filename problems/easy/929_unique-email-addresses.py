class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        """
        Count the number of distinct actual email addresses after applying
        the rules: ignore '.' in local name, ignore everything after first '+'.
        """
        seen = set()  # Stores processed unique email addresses

        for email in emails:
            # Split into local and domain parts at the unique '@'
            local, domain = email.split('@')

            # Remove all '.' from the local part
            local = local.replace('.', '')

            # If there is a '+', keep only the part before it
            plus_index = local.find('+')
            if plus_index != -1:
                local = local[:plus_index]

            # Reconstruct the canonical form and add to the set
            canonical = f"{local}@{domain}"
            seen.add(canonical)

        return len(seen)