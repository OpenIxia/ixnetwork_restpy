from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoceBaseHeader(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoceBaseHeader"
    _SDM_ATT_MAP = {
        "BaseHeaderOpcode": "metaRoceBaseHeader.baseHeader.opcode-1",
        "BaseHeaderReserved": "metaRoceBaseHeader.baseHeader.reserved-2",
        "BaseHeaderVersion": "metaRoceBaseHeader.baseHeader.version-3",
        "BaseHeaderFlowId": "metaRoceBaseHeader.baseHeader.flowId-4",
        "BaseHeaderDestinationQp": "metaRoceBaseHeader.baseHeader.destinationQp-5",
        "BaseHeaderSourceQp": "metaRoceBaseHeader.baseHeader.sourceQp-6",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoceBaseHeader, self).__init__(parent, list_op)

    @property
    def BaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 192
        Value Format: decimal
        Available enum values: Send (METH + Pyld), 192, Send with Immediate (METH + ImmDt + Pyld), 193, Write with Immediate (METH + RETH + ImmDt + Pyld), 194, Send with Invalidate (METH + IETH + Pyld), 195, Send Last (METH + Pyld), 196, Write (METH + RETH + Pyld), 198, Write with Immediate (METH + RETH + Pyld), 199, Read Request (METH + RETH), 204, Read Request with Immediate (METH + RETH + ImmDt), 205, Read Response (METH + Pyld), 207, RNR-Cancel (RNR-Cancel), 208, Selective Ack (SAETH), 209, Atomic Ack (METH + AtomicAckETH), 210, FetchAdd (METH + AtomicETH), 212, CmpSwap (METH + AtomicETH), 213, Reliable Control (METH + Control + Pyld), 222, Unreliable Control (Control + Pyld), 223
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BaseHeaderOpcode"])
        )

    @property
    def BaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BaseHeaderReserved"])
        )

    @property
    def BaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BaseHeaderVersion"])
        )

    @property
    def BaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BaseHeaderFlowId"])
        )

    @property
    def BaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BaseHeaderDestinationQp"])
        )

    @property
    def BaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BaseHeaderSourceQp"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
