import secrets
import string


class PseudonymManager:
    """
    Generates and manages pseudonyms for vehicles.
    """

    @staticmethod
    def generate_pseudonyms(count=5):
        """
        Generate a list of unique pseudonyms.
        """

        pseudonyms = []
        alphabet = string.ascii_uppercase + string.digits

        while len(pseudonyms) < count:

            pseudonym = "PSN_" + "".join(
                secrets.choice(alphabet)
                for _ in range(8)
            )

            if pseudonym not in pseudonyms:
                pseudonyms.append(pseudonym)

        return pseudonyms