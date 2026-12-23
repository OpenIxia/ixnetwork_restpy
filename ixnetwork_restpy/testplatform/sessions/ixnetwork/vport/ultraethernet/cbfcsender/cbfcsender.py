# MIT LICENSE
#
# Copyright 1997 - 2020 by IXIA Keysight
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"),
# to deal in the Software without restriction, including without limitation
# the rights to use, copy, modify, merge, publish, distribute, sublicense,
# and/or sell copies of the Software, and to permit persons to whom the
# Software is furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
import sys
from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files

if sys.version_info >= (3, 5):
    from typing import List, Any, Union


class CbfcSender(Base):
    """
    The CbfcSender class encapsulates a required cbfcSender resource which will be retrieved from the server every time the property is accessed.
    """

    __slots__ = ()
    _SDM_NAME = "cbfcSender"
    _SDM_ATT_MAP = {
        "CcCID": "ccCID",
        "CcDestMACAddress": "ccDestMACAddress",
        "CcMsgTimer": "ccMsgTimer",
        "CcSrcMACAddress": "ccSrcMACAddress",
        "CellSize": "cellSize",
        "CreditMode": "creditMode",
        "Enable": "enable",
        "EnableCCType1Msg": "enableCCType1Msg",
        "EnableCCType2Msg": "enableCCType2Msg",
        "EsunEtherType": "esunEtherType",
        "LlrEligible": "llrEligible",
        "PktOverhead": "pktOverhead",
        "Priority": "priority",
        "Protocol": "protocol",
        "TotalCredit": "totalCredit",
        "VcCount": "vcCount",
    }
    _SDM_ENUM_MAP = {
        "cellSize": ["32", "56", "64", "128", "256", "512", "1024", "2048"],
        "creditMode": ["perPort", "perVC"],
        "priority": ["vlanPcpDei", "dscp", "esunCos"],
    }

    def __init__(self, parent, list_op=False):
        super(CbfcSender, self).__init__(parent, list_op)

    @property
    def State(self):
        """
        Returns
        -------
        - obj(ixnetwork_restpy.testplatform.sessions.ixnetwork.vport.ultraethernet.cbfcsender.state.state.State): An instance of the State class

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        from ixnetwork_restpy.testplatform.sessions.ixnetwork.vport.ultraethernet.cbfcsender.state.state import (
            State,
        )

        if len(self._object_properties) > 0:
            if self._properties.get("State", None) is not None:
                return self._properties.get("State")
        return State(self)._select()

    @property
    def Vc(self):
        """
        Returns
        -------
        - obj(ixnetwork_restpy.testplatform.sessions.ixnetwork.vport.ultraethernet.cbfcsender.vc.vc.Vc): An instance of the Vc class

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        from ixnetwork_restpy.testplatform.sessions.ixnetwork.vport.ultraethernet.cbfcsender.vc.vc import (
            Vc,
        )

        if len(self._object_properties) > 0:
            if self._properties.get("Vc", None) is not None:
                return self._properties.get("Vc")
        return Vc(self)

    @property
    def CcCID(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Company ID (CID) used in CBFC CC messages. Entered as hexadecimal value (for example FA7ACB).
        """
        return self._get_attribute(self._SDM_ATT_MAP["CcCID"])

    @CcCID.setter
    def CcCID(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["CcCID"], value)

    @property
    def CcDestMACAddress(self):
        # type: () -> str
        """
        Returns
        -------
        - str: MAC address of the destination station used in CBFC CC Messages (format: XX:XX:XX:XX:XX:XX).
        """
        return self._get_attribute(self._SDM_ATT_MAP["CcDestMACAddress"])

    @CcDestMACAddress.setter
    def CcDestMACAddress(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["CcDestMACAddress"], value)

    @property
    def CcMsgTimer(self):
        # type: () -> int
        """
        Returns
        -------
        - number: Interval in microseconds between consecutive CC messages. Range: [1, 250000].
        """
        return self._get_attribute(self._SDM_ATT_MAP["CcMsgTimer"])

    @CcMsgTimer.setter
    def CcMsgTimer(self, value):
        # type: (int) -> None
        self._set_attribute(self._SDM_ATT_MAP["CcMsgTimer"], value)

    @property
    def CcSrcMACAddress(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Source MAC address of CC Messages (format: XX:XX:XX:XX:XX:XX).
        """
        return self._get_attribute(self._SDM_ATT_MAP["CcSrcMACAddress"])

    @CcSrcMACAddress.setter
    def CcSrcMACAddress(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["CcSrcMACAddress"], value)

    @property
    def CellSize(self):
        # type: () -> str
        """
        Returns
        -------
        - str(32 | 56 | 64 | 128 | 256 | 512 | 1024 | 2048): The number of bytes represented by each credit.
        """
        return self._get_attribute(self._SDM_ATT_MAP["CellSize"])

    @CellSize.setter
    def CellSize(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["CellSize"], value)

    @property
    def CreditMode(self):
        # type: () -> str
        """
        Returns
        -------
        - str(perPort | perVC): Selects CBFC credit accounting mode: Per Port or Per VC.
        """
        return self._get_attribute(self._SDM_ATT_MAP["CreditMode"])

    @CreditMode.setter
    def CreditMode(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["CreditMode"], value)

    @property
    def Enable(self):
        # type: () -> bool
        """
        Returns
        -------
        - bool: Enables CBFC Sender on this port.
        """
        return self._get_attribute(self._SDM_ATT_MAP["Enable"])

    @Enable.setter
    def Enable(self, value):
        # type: (bool) -> None
        self._set_attribute(self._SDM_ATT_MAP["Enable"], value)

    @property
    def EnableCCType1Msg(self):
        # type: () -> bool
        """
        Returns
        -------
        - bool: Enables transmission of Type-1 CC messages.
        """
        return self._get_attribute(self._SDM_ATT_MAP["EnableCCType1Msg"])

    @EnableCCType1Msg.setter
    def EnableCCType1Msg(self, value):
        # type: (bool) -> None
        self._set_attribute(self._SDM_ATT_MAP["EnableCCType1Msg"], value)

    @property
    def EnableCCType2Msg(self):
        # type: () -> bool
        """
        Returns
        -------
        - bool: Enables transmission of Type-2 CC messages.
        """
        return self._get_attribute(self._SDM_ATT_MAP["EnableCCType2Msg"])

    @EnableCCType2Msg.setter
    def EnableCCType2Msg(self, value):
        # type: (bool) -> None
        self._set_attribute(self._SDM_ATT_MAP["EnableCCType2Msg"], value)

    @property
    def EsunEtherType(self):
        # type: () -> str
        """
        Returns
        -------
        - str: EtherType used to identify ESUN traffic for VC mapping. Entered as hexadecimal (for example 0xFFFF). Valid range: [0x0600, 0xFFFF], excluding EtherTypes reserved for other protocols.
        """
        return self._get_attribute(self._SDM_ATT_MAP["EsunEtherType"])

    @EsunEtherType.setter
    def EsunEtherType(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["EsunEtherType"], value)

    @property
    def LlrEligible(self):
        # type: () -> bool
        """
        Returns
        -------
        - bool: Indicates whether this port is LLR (Link Level Retry) eligible.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LlrEligible"])

    @LlrEligible.setter
    def LlrEligible(self, value):
        # type: (bool) -> None
        self._set_attribute(self._SDM_ATT_MAP["LlrEligible"], value)

    @property
    def PktOverhead(self):
        # type: () -> int
        """
        Returns
        -------
        - number: The number of bytes required on a per-packet basis as overhead in the receiver's input buffer. Range: [-16, 127].
        """
        return self._get_attribute(self._SDM_ATT_MAP["PktOverhead"])

    @PktOverhead.setter
    def PktOverhead(self, value):
        # type: (int) -> None
        self._set_attribute(self._SDM_ATT_MAP["PktOverhead"], value)

    @property
    def Priority(self):
        # type: () -> str
        """
        Returns
        -------
        - str(vlanPcpDei | dscp | esunCos): Selects priority classification used for traffic mapping (for example VLAN PCP/DEI or IP traffic class).
        """
        return self._get_attribute(self._SDM_ATT_MAP["Priority"])

    @Priority.setter
    def Priority(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["Priority"], value)

    @property
    def Protocol(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str[vlan | ipv4 | ipv6 | esun]): Selects traffic classification basis for VC mapping (for example VLAN PCP/DEI and/or IP DSCP).
        """
        return self._get_attribute(self._SDM_ATT_MAP["Protocol"])

    @Protocol.setter
    def Protocol(self, value):
        # type: (List[str]) -> None
        self._set_attribute(self._SDM_ATT_MAP["Protocol"], value)

    @property
    def TotalCredit(self):
        # type: () -> int
        """
        Returns
        -------
        - number: Credit limit when credit mode is per port. Range: [0, 524287].
        """
        return self._get_attribute(self._SDM_ATT_MAP["TotalCredit"])

    @TotalCredit.setter
    def TotalCredit(self, value):
        # type: (int) -> None
        self._set_attribute(self._SDM_ATT_MAP["TotalCredit"], value)

    @property
    def VcCount(self):
        # type: () -> int
        """
        Returns
        -------
        - number: Number of VCs configured for this sender port. Range: [0, 32].
        """
        return self._get_attribute(self._SDM_ATT_MAP["VcCount"])

    @VcCount.setter
    def VcCount(self, value):
        # type: (int) -> None
        self._set_attribute(self._SDM_ATT_MAP["VcCount"], value)

    def update(
        self,
        CcCID=None,
        CcDestMACAddress=None,
        CcMsgTimer=None,
        CcSrcMACAddress=None,
        CellSize=None,
        CreditMode=None,
        Enable=None,
        EnableCCType1Msg=None,
        EnableCCType2Msg=None,
        EsunEtherType=None,
        LlrEligible=None,
        PktOverhead=None,
        Priority=None,
        Protocol=None,
        TotalCredit=None,
        VcCount=None,
    ):
        # type: (str, str, int, str, str, str, bool, bool, bool, str, bool, int, str, List[str], int, int) -> CbfcSender
        """Updates cbfcSender resource on the server.

        Args
        ----
        - CcCID (str): Company ID (CID) used in CBFC CC messages. Entered as hexadecimal value (for example FA7ACB).
        - CcDestMACAddress (str): MAC address of the destination station used in CBFC CC Messages (format: XX:XX:XX:XX:XX:XX).
        - CcMsgTimer (number): Interval in microseconds between consecutive CC messages. Range: [1, 250000].
        - CcSrcMACAddress (str): Source MAC address of CC Messages (format: XX:XX:XX:XX:XX:XX).
        - CellSize (str(32 | 56 | 64 | 128 | 256 | 512 | 1024 | 2048)): The number of bytes represented by each credit.
        - CreditMode (str(perPort | perVC)): Selects CBFC credit accounting mode: Per Port or Per VC.
        - Enable (bool): Enables CBFC Sender on this port.
        - EnableCCType1Msg (bool): Enables transmission of Type-1 CC messages.
        - EnableCCType2Msg (bool): Enables transmission of Type-2 CC messages.
        - EsunEtherType (str): EtherType used to identify ESUN traffic for VC mapping. Entered as hexadecimal (for example 0xFFFF). Valid range: [0x0600, 0xFFFF], excluding EtherTypes reserved for other protocols.
        - LlrEligible (bool): Indicates whether this port is LLR (Link Level Retry) eligible.
        - PktOverhead (number): The number of bytes required on a per-packet basis as overhead in the receiver's input buffer. Range: [-16, 127].
        - Priority (str(vlanPcpDei | dscp | esunCos)): Selects priority classification used for traffic mapping (for example VLAN PCP/DEI or IP traffic class).
        - Protocol (list(str[vlan | ipv4 | ipv6 | esun])): Selects traffic classification basis for VC mapping (for example VLAN PCP/DEI and/or IP DSCP).
        - TotalCredit (number): Credit limit when credit mode is per port. Range: [0, 524287].
        - VcCount (number): Number of VCs configured for this sender port. Range: [0, 32].

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._update(self._map_locals(self._SDM_ATT_MAP, locals()))

    def find(
        self,
        CcCID=None,
        CcDestMACAddress=None,
        CcMsgTimer=None,
        CcSrcMACAddress=None,
        CellSize=None,
        CreditMode=None,
        Enable=None,
        EnableCCType1Msg=None,
        EnableCCType2Msg=None,
        EsunEtherType=None,
        LlrEligible=None,
        PktOverhead=None,
        Priority=None,
        Protocol=None,
        TotalCredit=None,
        VcCount=None,
    ):
        # type: (str, str, int, str, str, str, bool, bool, bool, str, bool, int, str, List[str], int, int) -> CbfcSender
        """Finds and retrieves cbfcSender resources from the server.

        All named parameters are evaluated on the server using regex. The named parameters can be used to selectively retrieve cbfcSender resources from the server.
        To retrieve an exact match ensure the parameter value starts with ^ and ends with $
        By default the find method takes no parameters and will retrieve all cbfcSender resources from the server.

        Args
        ----
        - CcCID (str): Company ID (CID) used in CBFC CC messages. Entered as hexadecimal value (for example FA7ACB).
        - CcDestMACAddress (str): MAC address of the destination station used in CBFC CC Messages (format: XX:XX:XX:XX:XX:XX).
        - CcMsgTimer (number): Interval in microseconds between consecutive CC messages. Range: [1, 250000].
        - CcSrcMACAddress (str): Source MAC address of CC Messages (format: XX:XX:XX:XX:XX:XX).
        - CellSize (str(32 | 56 | 64 | 128 | 256 | 512 | 1024 | 2048)): The number of bytes represented by each credit.
        - CreditMode (str(perPort | perVC)): Selects CBFC credit accounting mode: Per Port or Per VC.
        - Enable (bool): Enables CBFC Sender on this port.
        - EnableCCType1Msg (bool): Enables transmission of Type-1 CC messages.
        - EnableCCType2Msg (bool): Enables transmission of Type-2 CC messages.
        - EsunEtherType (str): EtherType used to identify ESUN traffic for VC mapping. Entered as hexadecimal (for example 0xFFFF). Valid range: [0x0600, 0xFFFF], excluding EtherTypes reserved for other protocols.
        - LlrEligible (bool): Indicates whether this port is LLR (Link Level Retry) eligible.
        - PktOverhead (number): The number of bytes required on a per-packet basis as overhead in the receiver's input buffer. Range: [-16, 127].
        - Priority (str(vlanPcpDei | dscp | esunCos)): Selects priority classification used for traffic mapping (for example VLAN PCP/DEI or IP traffic class).
        - Protocol (list(str[vlan | ipv4 | ipv6 | esun])): Selects traffic classification basis for VC mapping (for example VLAN PCP/DEI and/or IP DSCP).
        - TotalCredit (number): Credit limit when credit mode is per port. Range: [0, 524287].
        - VcCount (number): Number of VCs configured for this sender port. Range: [0, 32].

        Returns
        -------
        - self: This instance with matching cbfcSender resources retrieved from the server available through an iterator or index

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._select(self._map_locals(self._SDM_ATT_MAP, locals()))

    def read(self, href):
        """Retrieves a single instance of cbfcSender data from the server.

        Args
        ----
        - href (str): An href to the instance to be retrieved

        Returns
        -------
        - self: This instance with the cbfcSender resources from the server available through an iterator or index

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._read(href)
