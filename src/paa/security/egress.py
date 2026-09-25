from urllib.parse import urlparse
import ipaddress, socket
class EgressPolicy:
    def __init__(self, allowed_hosts:set[str]): self.allowed_hosts=allowed_hosts
    def validate_url(self,url:str):
        p=urlparse(url)
        if p.scheme!="https" or not p.hostname or p.hostname not in self.allowed_hosts: raise ValueError("egress denied")
        for info in socket.getaddrinfo(p.hostname,443):
            ip=ipaddress.ip_address(info[4][0])
            if ip.is_private or ip.is_loopback or ip.is_link_local: raise ValueError("SSRF destination denied")
        return url
