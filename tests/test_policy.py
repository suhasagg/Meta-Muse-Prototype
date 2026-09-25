import pytest
from paa.security.policy import PolicyEngine
from paa.core.models import Action,Risk
def test_reads_allowed_without_approval():
    d=PolicyEngine().evaluate(Action(agent="x",tool="web.search",risk=Risk.READ))
    assert d.allow and not d.approval_required
def test_transactions_need_approval():
    d=PolicyEngine().evaluate(Action(agent="x",tool="payment.charge",risk=Risk.TRANSACT))
    assert d.allow and d.approval_required
def test_dangerous_tool_denied():
    d=PolicyEngine().evaluate(Action(agent="x",tool="shell",risk=Risk.PRIVILEGED))
    assert not d.allow
