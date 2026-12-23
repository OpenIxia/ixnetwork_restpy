from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class Ufh32(Base):
    __slots__ = ()
    _SDM_NAME = "ufh32"
    _SDM_ATT_MAP = {
        "FlagsV": "ufh32.ufh32.flags.v-1",
        "FlagsW": "ufh32.ufh32.flags.w-2",
        "FlagsRsvd1": "ufh32.ufh32.flags.rsvd1-3",
        "FlagsRsvd2": "ufh32.ufh32.flags.rsvd2-4",
        "DaEncodeZ": "ufh32.ufh32.daEncode.z-5",
        "DaEncodeY": "ufh32.ufh32.daEncode.y-6",
        "DaEncodeX": "ufh32.ufh32.daEncode.x-7",
        "DaEncodeM": "ufh32.ufh32.daEncode.m-8",
        "Ufh32Opaque": "ufh32.ufh32.opaque-9",
        "Ufh32DstAddr": "ufh32.ufh32.dstAddr-10",
        "Ufh32HopLimit": "ufh32.ufh32.hopLimit-11",
        "SaEncodeZ": "ufh32.ufh32.saEncode.z-12",
        "SaEncodeY": "ufh32.ufh32.saEncode.y-13",
        "SaEncodeX": "ufh32.ufh32.saEncode.x-14",
        "SaEncodeM": "ufh32.ufh32.saEncode.m-15",
        "Ufh32Dscp": "ufh32.ufh32.dscp-16",
        "Ufh32Ecn": "ufh32.ufh32.ecn-17",
        "Ufh32SrcAddr": "ufh32.ufh32.srcAddr-18",
        "Ufh32EtherType": "ufh32.ufh32.etherType-19",
    }

    def __init__(self, parent, list_op=False):
        super(Ufh32, self).__init__(parent, list_op)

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
        Default Value: 0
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
    def Ufh32Opaque(self):
        """
        Display Name: opaque [8:15]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh32Opaque"]))

    @property
    def Ufh32DstAddr(self):
        """
        Display Name: dst_addr [16:47]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh32DstAddr"]))

    @property
    def Ufh32HopLimit(self):
        """
        Display Name: hop_limit [0:3]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh32HopLimit"]))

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
    def Ufh32Dscp(self):
        """
        Display Name: dscp [8:13]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh32Dscp"]))

    @property
    def Ufh32Ecn(self):
        """
        Display Name: ecn [14:15]
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh32Ecn"]))

    @property
    def Ufh32SrcAddr(self):
        """
        Display Name: src_addr [16:47]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Ufh32SrcAddr"]))

    @property
    def Ufh32EtherType(self):
        """
        Display Name: EtherType
        Default Value: 0xFFFF
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["Ufh32EtherType"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
