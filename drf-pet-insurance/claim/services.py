import time
from .models import Claim


class ClaimProcessor:

    @staticmethod
    def process_claim(claim_id):
        # simulate delay (background work)
        time.sleep(2)

        claim = Claim.objects.get(id=claim_id)

        # simulate validation success
        claim.status = 'IN_REVIEW'
        claim.save()