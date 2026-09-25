import hmac, hashlib, base64, json, time, os
class ApprovalSigner:
    """Signed, expiring, action-bound approval tokens; replace env secret with KMS signing in prod."""
    def __init__(self, secret=None): self.secret=(secret or os.getenv("APPROVAL_HMAC_KEY","dev-only-change-me")).encode()
    def issue(self, action_id, tenant_id, ttl=300):
        p={"action_id":action_id,"tenant_id":tenant_id,"exp":int(time.time())+ttl}
        raw=json.dumps(p,sort_keys=True,separators=(",",":")).encode()
        sig=hmac.new(self.secret,raw,hashlib.sha256).digest()
        return base64.urlsafe_b64encode(raw+b"."+sig).decode()
    def verify(self, token, action_id, tenant_id):
        try:
            b=base64.urlsafe_b64decode(token.encode()); raw,sig=b.rsplit(b".",1)
            if not hmac.compare_digest(sig,hmac.new(self.secret,raw,hashlib.sha256).digest()): return False
            p=json.loads(raw); return p["action_id"]==action_id and p["tenant_id"]==tenant_id and p["exp"]>=time.time()
        except Exception: return False
