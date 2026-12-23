from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class Ufh16(Base):
    __slots__ = ()
    _SDM_NAME = "ufh16"
    _SDM_ATT_MAP = {
        "FlagsV": "ufh16.ufh16.flags.v-1",
        "FlagsW": "ufh16.ufh16.flags.w-2",
        "FlagsRsvd1": "ufh16.ufh16.flags.rsvd1-3",
        "FlagsRsvd2": "ufh16.ufh16.flags.rsvd2-4",
        "DaEncodeZ": "ufh16.ufh16.daEncode.z-5",
        "DaEncodeY": "ufh16.ufh16.daEncode.y-6",
        "DaEncodeX": "ufh16.ufh16.daEncode.x-7",
        "DaEncodeM": "ufh16.ufh16.daEncode.m-8",
        "Ufh16Opaque1": "ufh16.ufh16.opaque1-9",
        "Ufh16DstAddr": "ufh16.ufh16.dstAddr-10",
        "Ufh16Opaque2": "ufh16.ufh16.opaque2-11",
        "SaEncodeZ": "ufh16.ufh16.saEncode.z-12",
        "SaEncodeY": "ufh16.ufh16.saEncode.y-13",
        "SaEncodeX": "ufh16.ufh16.saEncode.x-14",
        "SaEncodeM": "ufh16.ufh16.saEncode.m-15",
        "Ufh16Dscp": "ufh16.ufh16.dscp-16",
        "Ufh16Ecn": "ufh16.ufh16.ecn-17",
        "Ufh16Opaque3": "ufh16.ufh16.opaque3-18",
        "Ufh16SrcAddr": "ufh16.ufh16.srcAddr-19",
        "Ufh16EtherType": "ufh16.ufh16.etherType-20",
    }

    def __init__(self, parent, list_op=False):
        super(Ufh16, self).__init__(parent, list_op)

    @property
    def FlagsV(self):
        """
        Display Name: v-bit
        Default Value: 0
        Value Format: decimal
        Available enum values: Current Version, 0, Future, 1
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["FlagsV"]))

    @property
    def FlagsW(self):
        """
        Display Name: w-bit
        Default Value: 1
        Value Format: decimal
        Available enum values: UFH_32, 0, UFH_16, 1
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["FlagsW"]))

    @property
    def FlagsRsvd1(self):
        """
        Display Name: rsvd
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["FlagsRsvd1"]))

    @property
    def FlagsRsvd2(self):
        """
        Display Name: rsvd
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["FlagsRsvd2"]))

    @property
    def DaEncodeZ(self):
        """
        Display Name: z-bit
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["DaEncodeZ"]))

    @property
    def DaEncodeY(self):
        """
        Display Name: y-bit
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["DaEncodeY"]))

    @property
    def DaEncodeX(self):
        """
        Display Name: x-bit
        Default Value: 1
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["DaEncodeX"]))

    @property
    def DaEncodeM(self):
        """
        Display Name: m-bit
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["DaEncodeM"]))

    @property
    def Ufh16Opaque1(self):
        """
        Display Name: opaque [8:31]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh16Opaque1"]))

    @property
    def Ufh16DstAddr(self):
        """
        Display Name: dst_addr [32:47]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh16DstAddr"]))

    @property
    def Ufh16Opaque2(self):
        """
        Display Name: opaque [0:3]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh16Opaque2"]))

    @property
    def SaEncodeZ(self):
        """
        Display Name: z-bit
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaEncodeZ"]))

    @property
    def SaEncodeY(self):
        """
        Display Name: y-bit
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaEncodeY"]))

    @property
    def SaEncodeX(self):
        """
        Display Name: x-bit
        Default Value: 1
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaEncodeX"]))

    @property
    def SaEncodeM(self):
        """
        Display Name: m-bit
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaEncodeM"]))

    @property
    def Ufh16Dscp(self):
        """
        Display Name: dscp [8:13]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh16Dscp"]))

    @property
    def Ufh16Ecn(self):
        """
        Display Name: ecn [14:15]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh16Ecn"]))

    @property
    def Ufh16Opaque3(self):
        """
        Display Name: opaque [16:31]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh16Opaque3"]))

    @property
    def Ufh16SrcAddr(self):
        """
        Display Name: src_addr [32:47]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh16SrcAddr"]))

    @property
    def Ufh16EtherType(self):
        """
        Display Name: EtherType
        Default Value: 0xFFFF
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["Ufh16EtherType"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
