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


class Flows(Base):
    """
    The Flows class encapsulates a list of flows resources that are managed by the user.
    A list of resources can be retrieved from the server using the Flows.find() method.
    The list can be managed by using the Flows.add() and Flows.remove() methods.
    """

    __slots__ = ()
    _SDM_NAME = "flows"
    _SDM_ATT_MAP = {
        "AllPeersAdded": "allPeersAdded",
        "BufferSize": "bufferSize",
        "BufferSizeRemote": "bufferSizeRemote",
        "BufferSizeUnit": "bufferSizeUnit",
        "BufferSizeUnitRemote": "bufferSizeUnitRemote",
        "ConnectionMode": "connectionMode",
        "ConnectionModeRemote": "connectionModeRemote",
        "Count": "count",
        "CustomQP": "customQP",
        "CustomizeQP": "customizeQP",
        "CustomizeRemoteQP": "customizeRemoteQP",
        "DescriptiveName": "descriptiveName",
        "DestinationMac": "destinationMac",
        "DestinationMacRemote": "destinationMacRemote",
        "Dscp": "dscp",
        "DscpRemote": "dscpRemote",
        "EcnVal": "ecnVal",
        "EcnValRemote": "ecnValRemote",
        "ExecuteCommands": "executeCommands",
        "ExecuteCommandsRemote": "executeCommandsRemote",
        "FlowControl": "flowControl",
        "FlowLoaded": "flowLoaded",
        "FlowType": "flowType",
        "ImmidtData": "immidtData",
        "ImmidtDataRemote": "immidtDataRemote",
        "InitialPSN": "initialPSN",
        "InitialPSNRemote": "initialPSNRemote",
        "LocalDataQP": "localDataQP",
        "LocalFCQP": "localFCQP",
        "LocalFCUdpSourcePort": "localFCUdpSourcePort",
        "LocalGwIP": "localGwIP",
        "LocalIP": "localIP",
        "LocalIPRemote": "localIPRemote",
        "LocalPeer": "localPeer",
        "LocalPeerRemote": "localPeerRemote",
        "LocalPeerRemoteList": "localPeerRemoteList",
        "LocalPrefix": "localPrefix",
        "LocalQPNumber": "localQPNumber",
        "LocalQPSetId": "localQPSetId",
        "MessageSize": "messageSize",
        "MessageSizeRemote": "messageSizeRemote",
        "MessageSizeUnit": "messageSizeUnit",
        "MessageSizeUnitRemote": "messageSizeUnitRemote",
        "Name": "name",
        "PeerNameList": "peerNameList",
        "QPNumber": "qPNumber",
        "RemoteDataQP": "remoteDataQP",
        "RemoteEndPoint": "remoteEndPoint",
        "RemoteFCQP": "remoteFCQP",
        "RemoteFCUdpSourcePort": "remoteFCUdpSourcePort",
        "RemoteGwIP": "remoteGwIP",
        "RemoteIP": "remoteIP",
        "RemoteIPRemote": "remoteIPRemote",
        "RemoteInitialPSNLearned": "remoteInitialPSNLearned",
        "RemoteKey": "remoteKey",
        "RemotePeer": "remotePeer",
        "RemotePeerList": "remotePeerList",
        "RemotePeerRemote": "remotePeerRemote",
        "RemotePrefix": "remotePrefix",
        "RemoteQP": "remoteQP",
        "RemoteQPNumber": "remoteQPNumber",
        "RemoteQPSetId": "remoteQPSetId",
        "RemoteVA": "remoteVA",
        "UdpSourcePort": "udpSourcePort",
        "UdpSourcePortRemote": "udpSourcePortRemote",
    }
    _SDM_ENUM_MAP = {
        "flowType": ["twoArm", "oneArm"],
    }

    def __init__(self, parent, list_op=False):
        super(Flows, self).__init__(parent, list_op)

    @property
    def AllPeersAdded(self):
        # type: () -> bool
        """
        Returns
        -------
        - bool: ResourceManager usage only - clear before adding to peerNameList, set to true once peerNameList is populated
        """
        return self._get_attribute(self._SDM_ATT_MAP["AllPeersAdded"])

    @AllPeersAdded.setter
    def AllPeersAdded(self, value):
        # type: (bool) -> None
        self._set_attribute(self._SDM_ATT_MAP["AllPeersAdded"], value)

    @property
    def BufferSize(self):
        # type: () -> 'Multivalue'
        """DEPRECATED
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Length of Buffer that needs to be transmitted to the remote end-point
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["BufferSize"]))

    @property
    def BufferSizeRemote(self):
        # type: () -> 'Multivalue'
        """DEPRECATED
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Length of Buffer that needs to be transmitted to the remote end-point
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BufferSizeRemote"])
        )

    @property
    def BufferSizeUnit(self):
        # type: () -> 'Multivalue'
        """DEPRECATED
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Buffer Size Unit
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BufferSizeUnit"])
        )

    @property
    def BufferSizeUnitRemote(self):
        # type: () -> 'Multivalue'
        """DEPRECATED
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Buffer Size Unit
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["BufferSizeUnitRemote"])
        )

    @property
    def ConnectionMode(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Connection Mode
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ConnectionMode"])
        )

    @property
    def ConnectionModeRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Connection Mode
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ConnectionModeRemote"])
        )

    @property
    def Count(self):
        # type: () -> int
        """
        Returns
        -------
        - number: Number of elements inside associated multiplier-scaled container object, e.g. number of devices inside a Device Group.
        """
        return self._get_attribute(self._SDM_ATT_MAP["Count"])

    @property
    def CustomQP(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Allow users to configure custom QP for this flow.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["CustomQP"]))

    @property
    def CustomizeQP(self):
        # type: () -> bool
        """
        Returns
        -------
        - bool: Allow users to configure custom QP for this flow.
        """
        return self._get_attribute(self._SDM_ATT_MAP["CustomizeQP"])

    @CustomizeQP.setter
    def CustomizeQP(self, value):
        # type: (bool) -> None
        self._set_attribute(self._SDM_ATT_MAP["CustomizeQP"], value)

    @property
    def CustomizeRemoteQP(self):
        # type: () -> bool
        """
        Returns
        -------
        - bool: Allow users to configure custom QP for this flow.
        """
        return self._get_attribute(self._SDM_ATT_MAP["CustomizeRemoteQP"])

    @CustomizeRemoteQP.setter
    def CustomizeRemoteQP(self, value):
        # type: (bool) -> None
        self._set_attribute(self._SDM_ATT_MAP["CustomizeRemoteQP"], value)

    @property
    def DescriptiveName(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Longer, more descriptive name for element. It's not guaranteed to be unique like -name-, but may offer more context.
        """
        return self._get_attribute(self._SDM_ATT_MAP["DescriptiveName"])

    @property
    def DestinationMac(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): The resolved gateway's MAC addresses
        """
        return self._get_attribute(self._SDM_ATT_MAP["DestinationMac"])

    @property
    def DestinationMacRemote(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): The resolved gateway's MAC addresses
        """
        return self._get_attribute(self._SDM_ATT_MAP["DestinationMacRemote"])

    @property
    def Dscp(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): DSCP
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["Dscp"]))

    @property
    def DscpRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): DSCP
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["DscpRemote"]))

    @property
    def EcnVal(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): ECN
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["EcnVal"]))

    @property
    def EcnValRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): ECN
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["EcnValRemote"]))

    @property
    def ExecuteCommands(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Execute Commands
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ExecuteCommands"])
        )

    @property
    def ExecuteCommandsRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Execute Commands
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ExecuteCommandsRemote"])
        )

    @property
    def FlowControl(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Determines whether flow control is enabled for this QP.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["FlowControl"]))

    @property
    def FlowLoaded(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): To detect end of flow load through scriptgen.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["FlowLoaded"]))

    @property
    def FlowType(self):
        # type: () -> str
        """
        Returns
        -------
        - str(twoArm | oneArm): Flow Type
        """
        return self._get_attribute(self._SDM_ATT_MAP["FlowType"])

    @FlowType.setter
    def FlowType(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["FlowType"], value)

    @property
    def ImmidtData(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Immediate Data field required for SEND/WRITE with Immediate verb
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["ImmidtData"]))

    @property
    def ImmidtDataRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Immediate Data field required for SEND/WRITE with Immediate verb
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ImmidtDataRemote"])
        )

    @property
    def InitialPSN(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Initial PSN.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["InitialPSN"]))

    @property
    def InitialPSNRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Initial PSN.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["InitialPSNRemote"])
        )

    @property
    def LocalDataQP(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Source QP Number of Data Flows.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalDataQP"])

    @property
    def LocalFCQP(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Source QP Number of FC Flows.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["LocalFCQP"]))

    @property
    def LocalFCUdpSourcePort(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): UDP Source Port of FC Flows.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["LocalFCUdpSourcePort"])
        )

    @property
    def LocalGwIP(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Local Gateway IP.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalGwIP"])

    @property
    def LocalIP(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Local IP.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalIP"])

    @property
    def LocalIPRemote(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Local IP.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalIPRemote"])

    @property
    def LocalPeer(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Local Peer Name.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalPeer"])

    @property
    def LocalPeerRemote(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Local Peer Name.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalPeerRemote"])

    @property
    def LocalPeerRemoteList(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Local Peer Name.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalPeerRemoteList"])

    @property
    def LocalPrefix(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Prefix Length.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalPrefix"])

    @property
    def LocalQPNumber(self):
        # type: () -> List[int]
        """
        Returns
        -------
        - list(number): Auto Assigned QP Number.
        """
        return self._get_attribute(self._SDM_ATT_MAP["LocalQPNumber"])

    @property
    def LocalQPSetId(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Indicates the ID of the QP Set to which the flow is part of.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["LocalQPSetId"]))

    @property
    def MessageSize(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Length of Message that needs to be transmitted to the remote end-point
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["MessageSize"]))

    @property
    def MessageSizeRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Length of Message that needs to be transmitted to the remote end-point
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["MessageSizeRemote"])
        )

    @property
    def MessageSizeUnit(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Message Size Unit
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["MessageSizeUnit"])
        )

    @property
    def MessageSizeUnitRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Message Size Unit
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["MessageSizeUnitRemote"])
        )

    @property
    def Name(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Name of NGPF element, guaranteed to be unique in Scenario
        """
        return self._get_attribute(self._SDM_ATT_MAP["Name"])

    @Name.setter
    def Name(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["Name"], value)

    @property
    def PeerNameList(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str):
        """
        return self._get_attribute(self._SDM_ATT_MAP["PeerNameList"])

    @PeerNameList.setter
    def PeerNameList(self, value):
        # type: (List[str]) -> None
        self._set_attribute(self._SDM_ATT_MAP["PeerNameList"], value)

    @property
    def QPNumber(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Auto Assigned QP Number.
        """
        return self._get_attribute(self._SDM_ATT_MAP["QPNumber"])

    @property
    def RemoteDataQP(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Source QP Number of Data Flows.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemoteDataQP"])

    @property
    def RemoteEndPoint(self):
        # type: () -> str
        """DEPRECATED
        Returns
        -------
        - str: Name of Remote RoCE protocol stack
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemoteEndPoint"])

    @RemoteEndPoint.setter
    def RemoteEndPoint(self, value):
        # type: (str) -> None
        self._set_attribute(self._SDM_ATT_MAP["RemoteEndPoint"], value)

    @property
    def RemoteFCQP(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Source QP Number of FC Flows.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RemoteFCQP"]))

    @property
    def RemoteFCUdpSourcePort(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): UDP Source Port of FC Flows.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RemoteFCUdpSourcePort"])
        )

    @property
    def RemoteGwIP(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Remote Gateway IP.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemoteGwIP"])

    @property
    def RemoteIP(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Remote IP.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemoteIP"])

    @property
    def RemoteIPRemote(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Remote IP.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemoteIPRemote"])

    @property
    def RemoteInitialPSNLearned(self):
        # type: () -> List[int]
        """
        Returns
        -------
        - list(number): Initial PSN.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemoteInitialPSNLearned"])

    @property
    def RemoteKey(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Remote Key.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RemoteKey"]))

    @property
    def RemotePeer(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Remote Peer Name.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemotePeer"])

    @property
    def RemotePeerList(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Remote Peer Name.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemotePeerList"])

    @property
    def RemotePeerRemote(self):
        # type: () -> str
        """
        Returns
        -------
        - str: Remote Peer Name.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemotePeerRemote"])

    @property
    def RemotePrefix(self):
        # type: () -> List[str]
        """
        Returns
        -------
        - list(str): Prefix Length.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemotePrefix"])

    @property
    def RemoteQP(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Custom QP Number.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RemoteQP"]))

    @property
    def RemoteQPNumber(self):
        # type: () -> List[int]
        """
        Returns
        -------
        - list(number): Auto Assigned QP Number.
        """
        return self._get_attribute(self._SDM_ATT_MAP["RemoteQPNumber"])

    @property
    def RemoteQPSetId(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Indicates the ID of the QP Set to which the flow is part of.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RemoteQPSetId"]))

    @property
    def RemoteVA(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): Remote Virtual Address.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RemoteVA"]))

    @property
    def UdpSourcePort(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): UDP Source Port.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["UdpSourcePort"]))

    @property
    def UdpSourcePortRemote(self):
        # type: () -> 'Multivalue'
        """
        Returns
        -------
        - obj(ixnetwork_restpy.multivalue.Multivalue): UDP Source Port.
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["UdpSourcePortRemote"])
        )

    def update(
        self,
        AllPeersAdded=None,
        CustomizeQP=None,
        CustomizeRemoteQP=None,
        FlowType=None,
        Name=None,
        PeerNameList=None,
        RemoteEndPoint=None,
    ):
        # type: (bool, bool, bool, str, str, List[str], str) -> Flows
        """Updates flows resource on the server.

        This method has some named parameters with a type: obj (Multivalue).
        The Multivalue class has documentation that details the possible values for those named parameters.

        Args
        ----
        - AllPeersAdded (bool): ResourceManager usage only - clear before adding to peerNameList, set to true once peerNameList is populated
        - CustomizeQP (bool): Allow users to configure custom QP for this flow.
        - CustomizeRemoteQP (bool): Allow users to configure custom QP for this flow.
        - FlowType (str(twoArm | oneArm)): Flow Type
        - Name (str): Name of NGPF element, guaranteed to be unique in Scenario
        - PeerNameList (list(str)):
        - RemoteEndPoint (str): Name of Remote RoCE protocol stack

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._update(self._map_locals(self._SDM_ATT_MAP, locals()))

    def add(
        self,
        AllPeersAdded=None,
        CustomizeQP=None,
        CustomizeRemoteQP=None,
        FlowType=None,
        Name=None,
        PeerNameList=None,
        RemoteEndPoint=None,
    ):
        # type: (bool, bool, bool, str, str, List[str], str) -> Flows
        """Adds a new flows resource on the server and adds it to the container.

        Args
        ----
        - AllPeersAdded (bool): ResourceManager usage only - clear before adding to peerNameList, set to true once peerNameList is populated
        - CustomizeQP (bool): Allow users to configure custom QP for this flow.
        - CustomizeRemoteQP (bool): Allow users to configure custom QP for this flow.
        - FlowType (str(twoArm | oneArm)): Flow Type
        - Name (str): Name of NGPF element, guaranteed to be unique in Scenario
        - PeerNameList (list(str)):
        - RemoteEndPoint (str): Name of Remote RoCE protocol stack

        Returns
        -------
        - self: This instance with all currently retrieved flows resources using find and the newly added flows resources available through an iterator or index

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))

    def remove(self):
        """Deletes all the contained flows resources in this instance from the server.

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        self._delete()

    def find(
        self,
        AllPeersAdded=None,
        Count=None,
        CustomizeQP=None,
        CustomizeRemoteQP=None,
        DescriptiveName=None,
        DestinationMac=None,
        DestinationMacRemote=None,
        FlowType=None,
        LocalDataQP=None,
        LocalGwIP=None,
        LocalIP=None,
        LocalIPRemote=None,
        LocalPeer=None,
        LocalPeerRemote=None,
        LocalPeerRemoteList=None,
        LocalPrefix=None,
        LocalQPNumber=None,
        Name=None,
        PeerNameList=None,
        QPNumber=None,
        RemoteDataQP=None,
        RemoteEndPoint=None,
        RemoteGwIP=None,
        RemoteIP=None,
        RemoteIPRemote=None,
        RemoteInitialPSNLearned=None,
        RemotePeer=None,
        RemotePeerList=None,
        RemotePeerRemote=None,
        RemotePrefix=None,
        RemoteQPNumber=None,
    ):
        # type: (bool, int, bool, bool, str, List[str], List[str], str, List[str], List[str], List[str], List[str], str, str, List[str], List[str], List[int], str, List[str], List[str], List[str], str, List[str], List[str], List[str], List[int], str, List[str], str, List[str], List[int]) -> Flows
        """Finds and retrieves flows resources from the server.

        All named parameters are evaluated on the server using regex. The named parameters can be used to selectively retrieve flows resources from the server.
        To retrieve an exact match ensure the parameter value starts with ^ and ends with $
        By default the find method takes no parameters and will retrieve all flows resources from the server.

        Args
        ----
        - AllPeersAdded (bool): ResourceManager usage only - clear before adding to peerNameList, set to true once peerNameList is populated
        - Count (number): Number of elements inside associated multiplier-scaled container object, e.g. number of devices inside a Device Group.
        - CustomizeQP (bool): Allow users to configure custom QP for this flow.
        - CustomizeRemoteQP (bool): Allow users to configure custom QP for this flow.
        - DescriptiveName (str): Longer, more descriptive name for element. It's not guaranteed to be unique like -name-, but may offer more context.
        - DestinationMac (list(str)): The resolved gateway's MAC addresses
        - DestinationMacRemote (list(str)): The resolved gateway's MAC addresses
        - FlowType (str(twoArm | oneArm)): Flow Type
        - LocalDataQP (list(str)): Source QP Number of Data Flows.
        - LocalGwIP (list(str)): Local Gateway IP.
        - LocalIP (list(str)): Local IP.
        - LocalIPRemote (list(str)): Local IP.
        - LocalPeer (str): Local Peer Name.
        - LocalPeerRemote (str): Local Peer Name.
        - LocalPeerRemoteList (list(str)): Local Peer Name.
        - LocalPrefix (list(str)): Prefix Length.
        - LocalQPNumber (list(number)): Auto Assigned QP Number.
        - Name (str): Name of NGPF element, guaranteed to be unique in Scenario
        - PeerNameList (list(str)):
        - QPNumber (list(str)): Auto Assigned QP Number.
        - RemoteDataQP (list(str)): Source QP Number of Data Flows.
        - RemoteEndPoint (str): Name of Remote RoCE protocol stack
        - RemoteGwIP (list(str)): Remote Gateway IP.
        - RemoteIP (list(str)): Remote IP.
        - RemoteIPRemote (list(str)): Remote IP.
        - RemoteInitialPSNLearned (list(number)): Initial PSN.
        - RemotePeer (str): Remote Peer Name.
        - RemotePeerList (list(str)): Remote Peer Name.
        - RemotePeerRemote (str): Remote Peer Name.
        - RemotePrefix (list(str)): Prefix Length.
        - RemoteQPNumber (list(number)): Auto Assigned QP Number.

        Returns
        -------
        - self: This instance with matching flows resources retrieved from the server available through an iterator or index

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._select(self._map_locals(self._SDM_ATT_MAP, locals()))

    def read(self, href):
        """Retrieves a single instance of flows data from the server.

        Args
        ----
        - href (str): An href to the instance to be retrieved

        Returns
        -------
        - self: This instance with the flows resources from the server available through an iterator or index

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._read(href)

    def AddDeleteTags(self, *args, **kwargs):
        # type: (*Any, **Any) -> None
        """Executes the addDeleteTags operation on the server.

        addDeleteTags(Arg2=bool, Arg3=bool, async_operation=bool)
        ---------------------------------------------------------
        - Arg2 (bool):
        - Arg3 (bool):
        - async_operation (bool=False): True to execute the operation asynchronously. Any subsequent rest api calls made through the Connection class will block until the operation is complete.

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        payload = {"Arg1": self.href}
        for i in range(len(args)):
            payload["Arg%s" % (i + 2)] = args[i]
        for item in kwargs.items():
            payload[item[0]] = item[1]
        return self._execute("addDeleteTags", payload=payload, response_object=None)

    def PerformActionOnAllObjects(self, *args, **kwargs):
        # type: (*Any, **Any) -> Union[str, None]
        """Executes the performActionOnAllObjects operation on the server.

        Action on All Objects

        performActionOnAllObjects(Arg2=string, async_operation=bool)string
        ------------------------------------------------------------------
        - Arg2 (str): Action Name
        - async_operation (bool=False): True to execute the operation asynchronously. Any subsequent rest api calls made through the Connection class will block until the operation is complete.
        - Returns str:

        Raises
        ------
        - NotFoundError: The requested resource does not exist on the server
        - ServerError: The server has encountered an uncategorized error condition
        """
        payload = {"Arg1": self.href}
        for i in range(len(args)):
            payload["Arg%s" % (i + 2)] = args[i]
        for item in kwargs.items():
            payload[item[0]] = item[1]
        return self._execute(
            "performActionOnAllObjects", payload=payload, response_object=None
        )

    def get_device_ids(
        self,
        PortNames=None,
        BufferSize=None,
        BufferSizeRemote=None,
        BufferSizeUnit=None,
        BufferSizeUnitRemote=None,
        ConnectionMode=None,
        ConnectionModeRemote=None,
        CustomQP=None,
        Dscp=None,
        DscpRemote=None,
        EcnVal=None,
        EcnValRemote=None,
        ExecuteCommands=None,
        ExecuteCommandsRemote=None,
        FlowControl=None,
        FlowLoaded=None,
        ImmidtData=None,
        ImmidtDataRemote=None,
        InitialPSN=None,
        InitialPSNRemote=None,
        LocalFCQP=None,
        LocalFCUdpSourcePort=None,
        LocalQPSetId=None,
        MessageSize=None,
        MessageSizeRemote=None,
        MessageSizeUnit=None,
        MessageSizeUnitRemote=None,
        RemoteFCQP=None,
        RemoteFCUdpSourcePort=None,
        RemoteKey=None,
        RemoteQP=None,
        RemoteQPSetId=None,
        RemoteVA=None,
        UdpSourcePort=None,
        UdpSourcePortRemote=None,
    ):
        """Base class infrastructure that gets a list of flows device ids encapsulated by this object.

        Use the optional regex parameters in the method to refine the list of device ids encapsulated by this object.

        Args
        ----
        - PortNames (str): optional regex of port names
        - BufferSize (str): optional regex of bufferSize
        - BufferSizeRemote (str): optional regex of bufferSizeRemote
        - BufferSizeUnit (str): optional regex of bufferSizeUnit
        - BufferSizeUnitRemote (str): optional regex of bufferSizeUnitRemote
        - ConnectionMode (str): optional regex of connectionMode
        - ConnectionModeRemote (str): optional regex of connectionModeRemote
        - CustomQP (str): optional regex of customQP
        - Dscp (str): optional regex of dscp
        - DscpRemote (str): optional regex of dscpRemote
        - EcnVal (str): optional regex of ecnVal
        - EcnValRemote (str): optional regex of ecnValRemote
        - ExecuteCommands (str): optional regex of executeCommands
        - ExecuteCommandsRemote (str): optional regex of executeCommandsRemote
        - FlowControl (str): optional regex of flowControl
        - FlowLoaded (str): optional regex of flowLoaded
        - ImmidtData (str): optional regex of immidtData
        - ImmidtDataRemote (str): optional regex of immidtDataRemote
        - InitialPSN (str): optional regex of initialPSN
        - InitialPSNRemote (str): optional regex of initialPSNRemote
        - LocalFCQP (str): optional regex of localFCQP
        - LocalFCUdpSourcePort (str): optional regex of localFCUdpSourcePort
        - LocalQPSetId (str): optional regex of localQPSetId
        - MessageSize (str): optional regex of messageSize
        - MessageSizeRemote (str): optional regex of messageSizeRemote
        - MessageSizeUnit (str): optional regex of messageSizeUnit
        - MessageSizeUnitRemote (str): optional regex of messageSizeUnitRemote
        - RemoteFCQP (str): optional regex of remoteFCQP
        - RemoteFCUdpSourcePort (str): optional regex of remoteFCUdpSourcePort
        - RemoteKey (str): optional regex of remoteKey
        - RemoteQP (str): optional regex of remoteQP
        - RemoteQPSetId (str): optional regex of remoteQPSetId
        - RemoteVA (str): optional regex of remoteVA
        - UdpSourcePort (str): optional regex of udpSourcePort
        - UdpSourcePortRemote (str): optional regex of udpSourcePortRemote

        Returns
        -------
        - list(int): A list of device ids that meets the regex criteria provided in the method parameters

        Raises
        ------
        - ServerError: The server has encountered an uncategorized error condition
        """
        return self._get_ngpf_device_ids(locals())
