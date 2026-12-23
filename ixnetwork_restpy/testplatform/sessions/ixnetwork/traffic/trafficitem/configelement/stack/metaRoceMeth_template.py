from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceMeth(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceMeth"
    _SDM_ATT_MAP = {
        "MethFsn": "metaRoceMeth.meth.fsn-1",
        "MethUna": "metaRoceMeth.meth.una-2",
        "MethTag": "metaRoceMeth.meth.tag-3",
        "MethAckRequest": "metaRoceMeth.meth.ackRequest-4",
        "MethRetransmission": "metaRoceMeth.meth.retransmission-5",
        "MethTimeout": "metaRoceMeth.meth.timeout-6",
        "MethReserved": "metaRoceMeth.meth.reserved-7",
        "MethPadding": "metaRoceMeth.meth.padding-8",
        "MethPosn": "metaRoceMeth.meth.posn-9",
        "MethCsn": "metaRoceMeth.meth.csn-10",
        "MethMsn": "metaRoceMeth.meth.msn-11",
        "MethRateHints": "metaRoceMeth.meth.rateHints-12",
        "MethTransmitTimestamp": "metaRoceMeth.meth.transmitTimestamp-13",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceMeth, self).__init__(parent, list_op)

    @property
    def MethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethFsn"]))

    @property
    def MethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethUna"]))

    @property
    def MethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethTag"]))

    @property
    def MethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["MethAckRequest"])
        )

    @property
    def MethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["MethRetransmission"])
        )

    @property
    def MethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethTimeout"]))

    @property
    def MethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethReserved"]))

    @property
    def MethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethPadding"]))

    @property
    def MethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethPosn"]))

    @property
    def MethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethCsn"]))

    @property
    def MethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethMsn"]))

    @property
    def MethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MethRateHints"]))

    @property
    def MethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["MethTransmitTimestamp"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
