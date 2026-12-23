from ixnetwork_restpy.base import Base
from ixnetwork_restpy.files import Files


class MetaRoce(Base):
    __slots__ = ()
    _SDM_NAME = "metaRoce"
    _SDM_ATT_MAP = {
        "BaseHeaderOpcode": "metaRoce.header.baseHeader.send.baseHeader.opcode-1",
        "BaseHeaderReserved": "metaRoce.header.baseHeader.send.baseHeader.reserved-2",
        "BaseHeaderVersion": "metaRoce.header.baseHeader.send.baseHeader.version-3",
        "BaseHeaderFlowId": "metaRoce.header.baseHeader.send.baseHeader.flowId-4",
        "BaseHeaderDestinationQp": "metaRoce.header.baseHeader.send.baseHeader.destinationQp-5",
        "BaseHeaderSourceQp": "metaRoce.header.baseHeader.send.baseHeader.sourceQp-6",
        "MethFsn": "metaRoce.header.baseHeader.send.meth.fsn-7",
        "MethUna": "metaRoce.header.baseHeader.send.meth.una-8",
        "MethTag": "metaRoce.header.baseHeader.send.meth.tag-9",
        "MethAckRequest": "metaRoce.header.baseHeader.send.meth.ackRequest-10",
        "MethRetransmission": "metaRoce.header.baseHeader.send.meth.retransmission-11",
        "MethTimeout": "metaRoce.header.baseHeader.send.meth.timeout-12",
        "MethReserved": "metaRoce.header.baseHeader.send.meth.reserved-13",
        "MethPadding": "metaRoce.header.baseHeader.send.meth.padding-14",
        "MethPosn": "metaRoce.header.baseHeader.send.meth.posn-15",
        "MethCsn": "metaRoce.header.baseHeader.send.meth.csn-16",
        "MethMsn": "metaRoce.header.baseHeader.send.meth.msn-17",
        "MethRateHints": "metaRoce.header.baseHeader.send.meth.rateHints-18",
        "MethTransmitTimestamp": "metaRoce.header.baseHeader.send.meth.transmitTimestamp-19",
        "SendwithimmediateBaseHeaderOpcode": "metaRoce.header.baseHeader.sendWithImmediate.baseHeader.opcode-20",
        "SendwithimmediateBaseHeaderReserved": "metaRoce.header.baseHeader.sendWithImmediate.baseHeader.reserved-21",
        "SendwithimmediateBaseHeaderVersion": "metaRoce.header.baseHeader.sendWithImmediate.baseHeader.version-22",
        "SendwithimmediateBaseHeaderFlowId": "metaRoce.header.baseHeader.sendWithImmediate.baseHeader.flowId-23",
        "SendwithimmediateBaseHeaderDestinationQp": "metaRoce.header.baseHeader.sendWithImmediate.baseHeader.destinationQp-24",
        "SendwithimmediateBaseHeaderSourceQp": "metaRoce.header.baseHeader.sendWithImmediate.baseHeader.sourceQp-25",
        "SendwithimmediateMethFsn": "metaRoce.header.baseHeader.sendWithImmediate.meth.fsn-26",
        "SendwithimmediateMethUna": "metaRoce.header.baseHeader.sendWithImmediate.meth.una-27",
        "SendwithimmediateMethTag": "metaRoce.header.baseHeader.sendWithImmediate.meth.tag-28",
        "SendwithimmediateMethAckRequest": "metaRoce.header.baseHeader.sendWithImmediate.meth.ackRequest-29",
        "SendwithimmediateMethRetransmission": "metaRoce.header.baseHeader.sendWithImmediate.meth.retransmission-30",
        "SendwithimmediateMethTimeout": "metaRoce.header.baseHeader.sendWithImmediate.meth.timeout-31",
        "SendwithimmediateMethReserved": "metaRoce.header.baseHeader.sendWithImmediate.meth.reserved-32",
        "SendwithimmediateMethPadding": "metaRoce.header.baseHeader.sendWithImmediate.meth.padding-33",
        "SendwithimmediateMethPosn": "metaRoce.header.baseHeader.sendWithImmediate.meth.posn-34",
        "SendwithimmediateMethCsn": "metaRoce.header.baseHeader.sendWithImmediate.meth.csn-35",
        "SendwithimmediateMethMsn": "metaRoce.header.baseHeader.sendWithImmediate.meth.msn-36",
        "SendwithimmediateMethRateHints": "metaRoce.header.baseHeader.sendWithImmediate.meth.rateHints-37",
        "SendwithimmediateMethTransmitTimestamp": "metaRoce.header.baseHeader.sendWithImmediate.meth.transmitTimestamp-38",
        "ImmDtImmediateData": "metaRoce.header.baseHeader.sendWithImmediate.immDt.immediateData-39",
        "WritewithimmediateBaseHeaderOpcode": "metaRoce.header.baseHeader.writeWithImmediate.baseHeader.opcode-40",
        "WritewithimmediateBaseHeaderReserved": "metaRoce.header.baseHeader.writeWithImmediate.baseHeader.reserved-41",
        "WritewithimmediateBaseHeaderVersion": "metaRoce.header.baseHeader.writeWithImmediate.baseHeader.version-42",
        "WritewithimmediateBaseHeaderFlowId": "metaRoce.header.baseHeader.writeWithImmediate.baseHeader.flowId-43",
        "WritewithimmediateBaseHeaderDestinationQp": "metaRoce.header.baseHeader.writeWithImmediate.baseHeader.destinationQp-44",
        "WritewithimmediateBaseHeaderSourceQp": "metaRoce.header.baseHeader.writeWithImmediate.baseHeader.sourceQp-45",
        "WritewithimmediateMethFsn": "metaRoce.header.baseHeader.writeWithImmediate.meth.fsn-46",
        "WritewithimmediateMethUna": "metaRoce.header.baseHeader.writeWithImmediate.meth.una-47",
        "WritewithimmediateMethTag": "metaRoce.header.baseHeader.writeWithImmediate.meth.tag-48",
        "WritewithimmediateMethAckRequest": "metaRoce.header.baseHeader.writeWithImmediate.meth.ackRequest-49",
        "WritewithimmediateMethRetransmission": "metaRoce.header.baseHeader.writeWithImmediate.meth.retransmission-50",
        "WritewithimmediateMethTimeout": "metaRoce.header.baseHeader.writeWithImmediate.meth.timeout-51",
        "WritewithimmediateMethReserved": "metaRoce.header.baseHeader.writeWithImmediate.meth.reserved-52",
        "WritewithimmediateMethPadding": "metaRoce.header.baseHeader.writeWithImmediate.meth.padding-53",
        "WritewithimmediateMethPosn": "metaRoce.header.baseHeader.writeWithImmediate.meth.posn-54",
        "WritewithimmediateMethCsn": "metaRoce.header.baseHeader.writeWithImmediate.meth.csn-55",
        "WritewithimmediateMethMsn": "metaRoce.header.baseHeader.writeWithImmediate.meth.msn-56",
        "WritewithimmediateMethRateHints": "metaRoce.header.baseHeader.writeWithImmediate.meth.rateHints-57",
        "WritewithimmediateMethTransmitTimestamp": "metaRoce.header.baseHeader.writeWithImmediate.meth.transmitTimestamp-58",
        "RethMessageAddress": "metaRoce.header.baseHeader.writeWithImmediate.reth.messageAddress-59",
        "RethRKey": "metaRoce.header.baseHeader.writeWithImmediate.reth.rKey-60",
        "RethMessageLength": "metaRoce.header.baseHeader.writeWithImmediate.reth.messageLength-61",
        "WritewithimmediateImmDtImmediateData": "metaRoce.header.baseHeader.writeWithImmediate.immDt.immediateData-62",
        "SendwithinvalidateBaseHeaderOpcode": "metaRoce.header.baseHeader.sendWithInvalidate.baseHeader.opcode-63",
        "SendwithinvalidateBaseHeaderReserved": "metaRoce.header.baseHeader.sendWithInvalidate.baseHeader.reserved-64",
        "SendwithinvalidateBaseHeaderVersion": "metaRoce.header.baseHeader.sendWithInvalidate.baseHeader.version-65",
        "SendwithinvalidateBaseHeaderFlowId": "metaRoce.header.baseHeader.sendWithInvalidate.baseHeader.flowId-66",
        "SendwithinvalidateBaseHeaderDestinationQp": "metaRoce.header.baseHeader.sendWithInvalidate.baseHeader.destinationQp-67",
        "SendwithinvalidateBaseHeaderSourceQp": "metaRoce.header.baseHeader.sendWithInvalidate.baseHeader.sourceQp-68",
        "SendwithinvalidateMethFsn": "metaRoce.header.baseHeader.sendWithInvalidate.meth.fsn-69",
        "SendwithinvalidateMethUna": "metaRoce.header.baseHeader.sendWithInvalidate.meth.una-70",
        "SendwithinvalidateMethTag": "metaRoce.header.baseHeader.sendWithInvalidate.meth.tag-71",
        "SendwithinvalidateMethAckRequest": "metaRoce.header.baseHeader.sendWithInvalidate.meth.ackRequest-72",
        "SendwithinvalidateMethRetransmission": "metaRoce.header.baseHeader.sendWithInvalidate.meth.retransmission-73",
        "SendwithinvalidateMethTimeout": "metaRoce.header.baseHeader.sendWithInvalidate.meth.timeout-74",
        "SendwithinvalidateMethReserved": "metaRoce.header.baseHeader.sendWithInvalidate.meth.reserved-75",
        "SendwithinvalidateMethPadding": "metaRoce.header.baseHeader.sendWithInvalidate.meth.padding-76",
        "SendwithinvalidateMethPosn": "metaRoce.header.baseHeader.sendWithInvalidate.meth.posn-77",
        "SendwithinvalidateMethCsn": "metaRoce.header.baseHeader.sendWithInvalidate.meth.csn-78",
        "SendwithinvalidateMethMsn": "metaRoce.header.baseHeader.sendWithInvalidate.meth.msn-79",
        "SendwithinvalidateMethRateHints": "metaRoce.header.baseHeader.sendWithInvalidate.meth.rateHints-80",
        "SendwithinvalidateMethTransmitTimestamp": "metaRoce.header.baseHeader.sendWithInvalidate.meth.transmitTimestamp-81",
        "IethRKey": "metaRoce.header.baseHeader.sendWithInvalidate.ieth.rKey-82",
        "SendlastBaseHeaderOpcode": "metaRoce.header.baseHeader.sendLast.baseHeader.opcode-83",
        "SendlastBaseHeaderReserved": "metaRoce.header.baseHeader.sendLast.baseHeader.reserved-84",
        "SendlastBaseHeaderVersion": "metaRoce.header.baseHeader.sendLast.baseHeader.version-85",
        "SendlastBaseHeaderFlowId": "metaRoce.header.baseHeader.sendLast.baseHeader.flowId-86",
        "SendlastBaseHeaderDestinationQp": "metaRoce.header.baseHeader.sendLast.baseHeader.destinationQp-87",
        "SendlastBaseHeaderSourceQp": "metaRoce.header.baseHeader.sendLast.baseHeader.sourceQp-88",
        "SendlastMethFsn": "metaRoce.header.baseHeader.sendLast.meth.fsn-89",
        "SendlastMethUna": "metaRoce.header.baseHeader.sendLast.meth.una-90",
        "SendlastMethTag": "metaRoce.header.baseHeader.sendLast.meth.tag-91",
        "SendlastMethAckRequest": "metaRoce.header.baseHeader.sendLast.meth.ackRequest-92",
        "SendlastMethRetransmission": "metaRoce.header.baseHeader.sendLast.meth.retransmission-93",
        "SendlastMethTimeout": "metaRoce.header.baseHeader.sendLast.meth.timeout-94",
        "SendlastMethReserved": "metaRoce.header.baseHeader.sendLast.meth.reserved-95",
        "SendlastMethPadding": "metaRoce.header.baseHeader.sendLast.meth.padding-96",
        "SendlastMethPosn": "metaRoce.header.baseHeader.sendLast.meth.posn-97",
        "SendlastMethCsn": "metaRoce.header.baseHeader.sendLast.meth.csn-98",
        "SendlastMethMsn": "metaRoce.header.baseHeader.sendLast.meth.msn-99",
        "SendlastMethRateHints": "metaRoce.header.baseHeader.sendLast.meth.rateHints-100",
        "SendlastMethTransmitTimestamp": "metaRoce.header.baseHeader.sendLast.meth.transmitTimestamp-101",
        "WriteBaseHeaderOpcode": "metaRoce.header.baseHeader.write.baseHeader.opcode-102",
        "WriteBaseHeaderReserved": "metaRoce.header.baseHeader.write.baseHeader.reserved-103",
        "WriteBaseHeaderVersion": "metaRoce.header.baseHeader.write.baseHeader.version-104",
        "WriteBaseHeaderFlowId": "metaRoce.header.baseHeader.write.baseHeader.flowId-105",
        "WriteBaseHeaderDestinationQp": "metaRoce.header.baseHeader.write.baseHeader.destinationQp-106",
        "WriteBaseHeaderSourceQp": "metaRoce.header.baseHeader.write.baseHeader.sourceQp-107",
        "WriteMethFsn": "metaRoce.header.baseHeader.write.meth.fsn-108",
        "WriteMethUna": "metaRoce.header.baseHeader.write.meth.una-109",
        "WriteMethTag": "metaRoce.header.baseHeader.write.meth.tag-110",
        "WriteMethAckRequest": "metaRoce.header.baseHeader.write.meth.ackRequest-111",
        "WriteMethRetransmission": "metaRoce.header.baseHeader.write.meth.retransmission-112",
        "WriteMethTimeout": "metaRoce.header.baseHeader.write.meth.timeout-113",
        "WriteMethReserved": "metaRoce.header.baseHeader.write.meth.reserved-114",
        "WriteMethPadding": "metaRoce.header.baseHeader.write.meth.padding-115",
        "WriteMethPosn": "metaRoce.header.baseHeader.write.meth.posn-116",
        "WriteMethCsn": "metaRoce.header.baseHeader.write.meth.csn-117",
        "WriteMethMsn": "metaRoce.header.baseHeader.write.meth.msn-118",
        "WriteMethRateHints": "metaRoce.header.baseHeader.write.meth.rateHints-119",
        "WriteMethTransmitTimestamp": "metaRoce.header.baseHeader.write.meth.transmitTimestamp-120",
        "WriteRethMessageAddress": "metaRoce.header.baseHeader.write.reth.messageAddress-121",
        "WriteRethRKey": "metaRoce.header.baseHeader.write.reth.rKey-122",
        "WriteRethMessageLength": "metaRoce.header.baseHeader.write.reth.messageLength-123",
        "WritewithimmediatenonfinalBaseHeaderOpcode": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.baseHeader.opcode-124",
        "WritewithimmediatenonfinalBaseHeaderReserved": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.baseHeader.reserved-125",
        "WritewithimmediatenonfinalBaseHeaderVersion": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.baseHeader.version-126",
        "WritewithimmediatenonfinalBaseHeaderFlowId": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.baseHeader.flowId-127",
        "WritewithimmediatenonfinalBaseHeaderDestinationQp": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.baseHeader.destinationQp-128",
        "WritewithimmediatenonfinalBaseHeaderSourceQp": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.baseHeader.sourceQp-129",
        "WritewithimmediatenonfinalMethFsn": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.fsn-130",
        "WritewithimmediatenonfinalMethUna": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.una-131",
        "WritewithimmediatenonfinalMethTag": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.tag-132",
        "WritewithimmediatenonfinalMethAckRequest": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.ackRequest-133",
        "WritewithimmediatenonfinalMethRetransmission": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.retransmission-134",
        "WritewithimmediatenonfinalMethTimeout": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.timeout-135",
        "WritewithimmediatenonfinalMethReserved": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.reserved-136",
        "WritewithimmediatenonfinalMethPadding": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.padding-137",
        "WritewithimmediatenonfinalMethPosn": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.posn-138",
        "WritewithimmediatenonfinalMethCsn": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.csn-139",
        "WritewithimmediatenonfinalMethMsn": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.msn-140",
        "WritewithimmediatenonfinalMethRateHints": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.rateHints-141",
        "WritewithimmediatenonfinalMethTransmitTimestamp": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.meth.transmitTimestamp-142",
        "WritewithimmediatenonfinalRethMessageAddress": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.reth.messageAddress-143",
        "WritewithimmediatenonfinalRethRKey": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.reth.rKey-144",
        "WritewithimmediatenonfinalRethMessageLength": "metaRoce.header.baseHeader.writeWithImmediateNonFinal.reth.messageLength-145",
        "ReadrequestBaseHeaderOpcode": "metaRoce.header.baseHeader.readRequest.baseHeader.opcode-146",
        "ReadrequestBaseHeaderReserved": "metaRoce.header.baseHeader.readRequest.baseHeader.reserved-147",
        "ReadrequestBaseHeaderVersion": "metaRoce.header.baseHeader.readRequest.baseHeader.version-148",
        "ReadrequestBaseHeaderFlowId": "metaRoce.header.baseHeader.readRequest.baseHeader.flowId-149",
        "ReadrequestBaseHeaderDestinationQp": "metaRoce.header.baseHeader.readRequest.baseHeader.destinationQp-150",
        "ReadrequestBaseHeaderSourceQp": "metaRoce.header.baseHeader.readRequest.baseHeader.sourceQp-151",
        "ReadrequestMethFsn": "metaRoce.header.baseHeader.readRequest.meth.fsn-152",
        "ReadrequestMethUna": "metaRoce.header.baseHeader.readRequest.meth.una-153",
        "ReadrequestMethTag": "metaRoce.header.baseHeader.readRequest.meth.tag-154",
        "ReadrequestMethAckRequest": "metaRoce.header.baseHeader.readRequest.meth.ackRequest-155",
        "ReadrequestMethRetransmission": "metaRoce.header.baseHeader.readRequest.meth.retransmission-156",
        "ReadrequestMethTimeout": "metaRoce.header.baseHeader.readRequest.meth.timeout-157",
        "ReadrequestMethReserved": "metaRoce.header.baseHeader.readRequest.meth.reserved-158",
        "ReadrequestMethPadding": "metaRoce.header.baseHeader.readRequest.meth.padding-159",
        "ReadrequestMethPosn": "metaRoce.header.baseHeader.readRequest.meth.posn-160",
        "ReadrequestMethCsn": "metaRoce.header.baseHeader.readRequest.meth.csn-161",
        "ReadrequestMethMsn": "metaRoce.header.baseHeader.readRequest.meth.msn-162",
        "ReadrequestMethRateHints": "metaRoce.header.baseHeader.readRequest.meth.rateHints-163",
        "ReadrequestMethTransmitTimestamp": "metaRoce.header.baseHeader.readRequest.meth.transmitTimestamp-164",
        "ReadrequestRethMessageAddress": "metaRoce.header.baseHeader.readRequest.reth.messageAddress-165",
        "ReadrequestRethRKey": "metaRoce.header.baseHeader.readRequest.reth.rKey-166",
        "ReadrequestRethMessageLength": "metaRoce.header.baseHeader.readRequest.reth.messageLength-167",
        "ReadrequestwithimmediateBaseHeaderOpcode": "metaRoce.header.baseHeader.readRequestWithImmediate.baseHeader.opcode-168",
        "ReadrequestwithimmediateBaseHeaderReserved": "metaRoce.header.baseHeader.readRequestWithImmediate.baseHeader.reserved-169",
        "ReadrequestwithimmediateBaseHeaderVersion": "metaRoce.header.baseHeader.readRequestWithImmediate.baseHeader.version-170",
        "ReadrequestwithimmediateBaseHeaderFlowId": "metaRoce.header.baseHeader.readRequestWithImmediate.baseHeader.flowId-171",
        "ReadrequestwithimmediateBaseHeaderDestinationQp": "metaRoce.header.baseHeader.readRequestWithImmediate.baseHeader.destinationQp-172",
        "ReadrequestwithimmediateBaseHeaderSourceQp": "metaRoce.header.baseHeader.readRequestWithImmediate.baseHeader.sourceQp-173",
        "ReadrequestwithimmediateMethFsn": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.fsn-174",
        "ReadrequestwithimmediateMethUna": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.una-175",
        "ReadrequestwithimmediateMethTag": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.tag-176",
        "ReadrequestwithimmediateMethAckRequest": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.ackRequest-177",
        "ReadrequestwithimmediateMethRetransmission": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.retransmission-178",
        "ReadrequestwithimmediateMethTimeout": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.timeout-179",
        "ReadrequestwithimmediateMethReserved": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.reserved-180",
        "ReadrequestwithimmediateMethPadding": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.padding-181",
        "ReadrequestwithimmediateMethPosn": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.posn-182",
        "ReadrequestwithimmediateMethCsn": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.csn-183",
        "ReadrequestwithimmediateMethMsn": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.msn-184",
        "ReadrequestwithimmediateMethRateHints": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.rateHints-185",
        "ReadrequestwithimmediateMethTransmitTimestamp": "metaRoce.header.baseHeader.readRequestWithImmediate.meth.transmitTimestamp-186",
        "ReadrequestwithimmediateRethMessageAddress": "metaRoce.header.baseHeader.readRequestWithImmediate.reth.messageAddress-187",
        "ReadrequestwithimmediateRethRKey": "metaRoce.header.baseHeader.readRequestWithImmediate.reth.rKey-188",
        "ReadrequestwithimmediateRethMessageLength": "metaRoce.header.baseHeader.readRequestWithImmediate.reth.messageLength-189",
        "ReadrequestwithimmediateImmDtImmediateData": "metaRoce.header.baseHeader.readRequestWithImmediate.immDt.immediateData-190",
        "ReadresponseBaseHeaderOpcode": "metaRoce.header.baseHeader.readResponse.baseHeader.opcode-191",
        "ReadresponseBaseHeaderReserved": "metaRoce.header.baseHeader.readResponse.baseHeader.reserved-192",
        "ReadresponseBaseHeaderVersion": "metaRoce.header.baseHeader.readResponse.baseHeader.version-193",
        "ReadresponseBaseHeaderFlowId": "metaRoce.header.baseHeader.readResponse.baseHeader.flowId-194",
        "ReadresponseBaseHeaderDestinationQp": "metaRoce.header.baseHeader.readResponse.baseHeader.destinationQp-195",
        "ReadresponseBaseHeaderSourceQp": "metaRoce.header.baseHeader.readResponse.baseHeader.sourceQp-196",
        "ReadresponseMethFsn": "metaRoce.header.baseHeader.readResponse.meth.fsn-197",
        "ReadresponseMethUna": "metaRoce.header.baseHeader.readResponse.meth.una-198",
        "ReadresponseMethTag": "metaRoce.header.baseHeader.readResponse.meth.tag-199",
        "ReadresponseMethAckRequest": "metaRoce.header.baseHeader.readResponse.meth.ackRequest-200",
        "ReadresponseMethRetransmission": "metaRoce.header.baseHeader.readResponse.meth.retransmission-201",
        "ReadresponseMethTimeout": "metaRoce.header.baseHeader.readResponse.meth.timeout-202",
        "ReadresponseMethReserved": "metaRoce.header.baseHeader.readResponse.meth.reserved-203",
        "ReadresponseMethPadding": "metaRoce.header.baseHeader.readResponse.meth.padding-204",
        "ReadresponseMethPosn": "metaRoce.header.baseHeader.readResponse.meth.posn-205",
        "ReadresponseMethCsn": "metaRoce.header.baseHeader.readResponse.meth.csn-206",
        "ReadresponseMethMsn": "metaRoce.header.baseHeader.readResponse.meth.msn-207",
        "ReadresponseMethRateHints": "metaRoce.header.baseHeader.readResponse.meth.rateHints-208",
        "ReadresponseMethTransmitTimestamp": "metaRoce.header.baseHeader.readResponse.meth.transmitTimestamp-209",
        "RnrcancelBaseHeaderOpcode": "metaRoce.header.baseHeader.rnrCancel.baseHeader.opcode-210",
        "RnrcancelBaseHeaderReserved": "metaRoce.header.baseHeader.rnrCancel.baseHeader.reserved-211",
        "RnrcancelBaseHeaderVersion": "metaRoce.header.baseHeader.rnrCancel.baseHeader.version-212",
        "RnrcancelBaseHeaderFlowId": "metaRoce.header.baseHeader.rnrCancel.baseHeader.flowId-213",
        "RnrcancelBaseHeaderDestinationQp": "metaRoce.header.baseHeader.rnrCancel.baseHeader.destinationQp-214",
        "RnrcancelBaseHeaderSourceQp": "metaRoce.header.baseHeader.rnrCancel.baseHeader.sourceQp-215",
        "RnrCancelFlowsAvailable": "metaRoce.header.baseHeader.rnrCancel.rnrCancel.flowsAvailable-216",
        "RnrCancelTag": "metaRoce.header.baseHeader.rnrCancel.rnrCancel.tag-217",
        "RnrCancelPostedCsn": "metaRoce.header.baseHeader.rnrCancel.rnrCancel.postedCsn-218",
        "RnrCancelReserved": "metaRoce.header.baseHeader.rnrCancel.rnrCancel.reserved-219",
        "RnrCancelRateHints": "metaRoce.header.baseHeader.rnrCancel.rnrCancel.rateHints-220",
        "SelectiveackBaseHeaderOpcode": "metaRoce.header.baseHeader.selectiveAck.baseHeader.opcode-221",
        "SelectiveackBaseHeaderReserved": "metaRoce.header.baseHeader.selectiveAck.baseHeader.reserved-222",
        "SelectiveackBaseHeaderVersion": "metaRoce.header.baseHeader.selectiveAck.baseHeader.version-223",
        "SelectiveackBaseHeaderFlowId": "metaRoce.header.baseHeader.selectiveAck.baseHeader.flowId-224",
        "SelectiveackBaseHeaderDestinationQp": "metaRoce.header.baseHeader.selectiveAck.baseHeader.destinationQp-225",
        "SelectiveackBaseHeaderSourceQp": "metaRoce.header.baseHeader.selectiveAck.baseHeader.sourceQp-226",
        "SaethReserved": "metaRoce.header.baseHeader.selectiveAck.saeth.reserved-227",
        "SaethCnp": "metaRoce.header.baseHeader.selectiveAck.saeth.cnp-228",
        "SaethTag": "metaRoce.header.baseHeader.selectiveAck.saeth.tag-229",
        "SaethCumulativeFsn": "metaRoce.header.baseHeader.selectiveAck.saeth.cumulativeFsn-230",
        "SaethMaxFsn": "metaRoce.header.baseHeader.selectiveAck.saeth.maxFsn-231",
        "SaethAckStatusType": "metaRoce.header.baseHeader.selectiveAck.saeth.ackStatusType-232",
        "SaethAckStatusDetail": "metaRoce.header.baseHeader.selectiveAck.saeth.ackStatusDetail-233",
        "SelectiveackSaethReserved": "metaRoce.header.baseHeader.selectiveAck.saeth.reserved-234",
        "SaethCdmsn": "metaRoce.header.baseHeader.selectiveAck.saeth.cdmsn-235",
        "SaethActivePortSet": "metaRoce.header.baseHeader.selectiveAck.saeth.activePortSet-236",
        "SelectiveackSaethReserved": "metaRoce.header.baseHeader.selectiveAck.saeth.reserved-237",
        "SaethRateHints": "metaRoce.header.baseHeader.selectiveAck.saeth.rateHints-238",
        "SaethEchoTimestamp": "metaRoce.header.baseHeader.selectiveAck.saeth.echoTimestamp-239",
        "FsnBitVectorFsnBitVector0": "metaRoce.header.baseHeader.selectiveAck.saeth.fsnBitVector.fsnBitVector0-240",
        "FsnBitVectorFsnBitVector1": "metaRoce.header.baseHeader.selectiveAck.saeth.fsnBitVector.fsnBitVector1-241",
        "FsnBitVectorFsnBitVector2": "metaRoce.header.baseHeader.selectiveAck.saeth.fsnBitVector.fsnBitVector2-242",
        "FsnBitVectorFsnBitVector3": "metaRoce.header.baseHeader.selectiveAck.saeth.fsnBitVector.fsnBitVector3-243",
        "FsnBitVectorFsnBitVector4": "metaRoce.header.baseHeader.selectiveAck.saeth.fsnBitVector.fsnBitVector4-244",
        "FsnBitVectorFsnBitVector5": "metaRoce.header.baseHeader.selectiveAck.saeth.fsnBitVector.fsnBitVector5-245",
        "FsnBitVectorFsnBitVector6": "metaRoce.header.baseHeader.selectiveAck.saeth.fsnBitVector.fsnBitVector6-246",
        "FsnBitVectorFsnBitVector7": "metaRoce.header.baseHeader.selectiveAck.saeth.fsnBitVector.fsnBitVector7-247",
        "RnrBitVectorRnrBitVector0": "metaRoce.header.baseHeader.selectiveAck.saeth.rnrBitVector.rnrBitVector0-248",
        "RnrBitVectorRnrBitVector1": "metaRoce.header.baseHeader.selectiveAck.saeth.rnrBitVector.rnrBitVector1-249",
        "RnrBitVectorRnrBitVector2": "metaRoce.header.baseHeader.selectiveAck.saeth.rnrBitVector.rnrBitVector2-250",
        "RnrBitVectorRnrBitVector3": "metaRoce.header.baseHeader.selectiveAck.saeth.rnrBitVector.rnrBitVector3-251",
        "RnrBitVectorRnrBitVector4": "metaRoce.header.baseHeader.selectiveAck.saeth.rnrBitVector.rnrBitVector4-252",
        "RnrBitVectorRnrBitVector5": "metaRoce.header.baseHeader.selectiveAck.saeth.rnrBitVector.rnrBitVector5-253",
        "RnrBitVectorRnrBitVector6": "metaRoce.header.baseHeader.selectiveAck.saeth.rnrBitVector.rnrBitVector6-254",
        "RnrBitVectorRnrBitVector7": "metaRoce.header.baseHeader.selectiveAck.saeth.rnrBitVector.rnrBitVector7-255",
        "AtomicackBaseHeaderOpcode": "metaRoce.header.baseHeader.atomicAck.baseHeader.opcode-256",
        "AtomicackBaseHeaderReserved": "metaRoce.header.baseHeader.atomicAck.baseHeader.reserved-257",
        "AtomicackBaseHeaderVersion": "metaRoce.header.baseHeader.atomicAck.baseHeader.version-258",
        "AtomicackBaseHeaderFlowId": "metaRoce.header.baseHeader.atomicAck.baseHeader.flowId-259",
        "AtomicackBaseHeaderDestinationQp": "metaRoce.header.baseHeader.atomicAck.baseHeader.destinationQp-260",
        "AtomicackBaseHeaderSourceQp": "metaRoce.header.baseHeader.atomicAck.baseHeader.sourceQp-261",
        "AtomicackMethFsn": "metaRoce.header.baseHeader.atomicAck.meth.fsn-262",
        "AtomicackMethUna": "metaRoce.header.baseHeader.atomicAck.meth.una-263",
        "AtomicackMethTag": "metaRoce.header.baseHeader.atomicAck.meth.tag-264",
        "AtomicackMethAckRequest": "metaRoce.header.baseHeader.atomicAck.meth.ackRequest-265",
        "AtomicackMethRetransmission": "metaRoce.header.baseHeader.atomicAck.meth.retransmission-266",
        "AtomicackMethTimeout": "metaRoce.header.baseHeader.atomicAck.meth.timeout-267",
        "AtomicackMethReserved": "metaRoce.header.baseHeader.atomicAck.meth.reserved-268",
        "AtomicackMethPadding": "metaRoce.header.baseHeader.atomicAck.meth.padding-269",
        "AtomicackMethPosn": "metaRoce.header.baseHeader.atomicAck.meth.posn-270",
        "AtomicackMethCsn": "metaRoce.header.baseHeader.atomicAck.meth.csn-271",
        "AtomicackMethMsn": "metaRoce.header.baseHeader.atomicAck.meth.msn-272",
        "AtomicackMethRateHints": "metaRoce.header.baseHeader.atomicAck.meth.rateHints-273",
        "AtomicackMethTransmitTimestamp": "metaRoce.header.baseHeader.atomicAck.meth.transmitTimestamp-274",
        "AtomicAckEthOriginalRemoteData": "metaRoce.header.baseHeader.atomicAck.atomicAckEth.originalRemoteData-275",
        "FetchaddBaseHeaderOpcode": "metaRoce.header.baseHeader.fetchAdd.baseHeader.opcode-276",
        "FetchaddBaseHeaderReserved": "metaRoce.header.baseHeader.fetchAdd.baseHeader.reserved-277",
        "FetchaddBaseHeaderVersion": "metaRoce.header.baseHeader.fetchAdd.baseHeader.version-278",
        "FetchaddBaseHeaderFlowId": "metaRoce.header.baseHeader.fetchAdd.baseHeader.flowId-279",
        "FetchaddBaseHeaderDestinationQp": "metaRoce.header.baseHeader.fetchAdd.baseHeader.destinationQp-280",
        "FetchaddBaseHeaderSourceQp": "metaRoce.header.baseHeader.fetchAdd.baseHeader.sourceQp-281",
        "FetchaddMethFsn": "metaRoce.header.baseHeader.fetchAdd.meth.fsn-282",
        "FetchaddMethUna": "metaRoce.header.baseHeader.fetchAdd.meth.una-283",
        "FetchaddMethTag": "metaRoce.header.baseHeader.fetchAdd.meth.tag-284",
        "FetchaddMethAckRequest": "metaRoce.header.baseHeader.fetchAdd.meth.ackRequest-285",
        "FetchaddMethRetransmission": "metaRoce.header.baseHeader.fetchAdd.meth.retransmission-286",
        "FetchaddMethTimeout": "metaRoce.header.baseHeader.fetchAdd.meth.timeout-287",
        "FetchaddMethReserved": "metaRoce.header.baseHeader.fetchAdd.meth.reserved-288",
        "FetchaddMethPadding": "metaRoce.header.baseHeader.fetchAdd.meth.padding-289",
        "FetchaddMethPosn": "metaRoce.header.baseHeader.fetchAdd.meth.posn-290",
        "FetchaddMethCsn": "metaRoce.header.baseHeader.fetchAdd.meth.csn-291",
        "FetchaddMethMsn": "metaRoce.header.baseHeader.fetchAdd.meth.msn-292",
        "FetchaddMethRateHints": "metaRoce.header.baseHeader.fetchAdd.meth.rateHints-293",
        "FetchaddMethTransmitTimestamp": "metaRoce.header.baseHeader.fetchAdd.meth.transmitTimestamp-294",
        "AtomicEthVirtualAddress": "metaRoce.header.baseHeader.fetchAdd.atomicEth.virtualAddress-295",
        "AtomicEthRKey": "metaRoce.header.baseHeader.fetchAdd.atomicEth.rKey-296",
        "AtomicEthSwapOrAddData": "metaRoce.header.baseHeader.fetchAdd.atomicEth.swapOrAddData-297",
        "AtomicEthCompareData": "metaRoce.header.baseHeader.fetchAdd.atomicEth.compareData-298",
        "CompareswapBaseHeaderOpcode": "metaRoce.header.baseHeader.compareSwap.baseHeader.opcode-299",
        "CompareswapBaseHeaderReserved": "metaRoce.header.baseHeader.compareSwap.baseHeader.reserved-300",
        "CompareswapBaseHeaderVersion": "metaRoce.header.baseHeader.compareSwap.baseHeader.version-301",
        "CompareswapBaseHeaderFlowId": "metaRoce.header.baseHeader.compareSwap.baseHeader.flowId-302",
        "CompareswapBaseHeaderDestinationQp": "metaRoce.header.baseHeader.compareSwap.baseHeader.destinationQp-303",
        "CompareswapBaseHeaderSourceQp": "metaRoce.header.baseHeader.compareSwap.baseHeader.sourceQp-304",
        "CompareswapMethFsn": "metaRoce.header.baseHeader.compareSwap.meth.fsn-305",
        "CompareswapMethUna": "metaRoce.header.baseHeader.compareSwap.meth.una-306",
        "CompareswapMethTag": "metaRoce.header.baseHeader.compareSwap.meth.tag-307",
        "CompareswapMethAckRequest": "metaRoce.header.baseHeader.compareSwap.meth.ackRequest-308",
        "CompareswapMethRetransmission": "metaRoce.header.baseHeader.compareSwap.meth.retransmission-309",
        "CompareswapMethTimeout": "metaRoce.header.baseHeader.compareSwap.meth.timeout-310",
        "CompareswapMethReserved": "metaRoce.header.baseHeader.compareSwap.meth.reserved-311",
        "CompareswapMethPadding": "metaRoce.header.baseHeader.compareSwap.meth.padding-312",
        "CompareswapMethPosn": "metaRoce.header.baseHeader.compareSwap.meth.posn-313",
        "CompareswapMethCsn": "metaRoce.header.baseHeader.compareSwap.meth.csn-314",
        "CompareswapMethMsn": "metaRoce.header.baseHeader.compareSwap.meth.msn-315",
        "CompareswapMethRateHints": "metaRoce.header.baseHeader.compareSwap.meth.rateHints-316",
        "CompareswapMethTransmitTimestamp": "metaRoce.header.baseHeader.compareSwap.meth.transmitTimestamp-317",
        "CompareswapAtomicEthVirtualAddress": "metaRoce.header.baseHeader.compareSwap.atomicEth.virtualAddress-318",
        "CompareswapAtomicEthRKey": "metaRoce.header.baseHeader.compareSwap.atomicEth.rKey-319",
        "AtomicEthSwapData": "metaRoce.header.baseHeader.compareSwap.atomicEth.swapData-320",
        "CompareswapAtomicEthCompareData": "metaRoce.header.baseHeader.compareSwap.atomicEth.compareData-321",
        "ReliablecontrolBaseHeaderOpcode": "metaRoce.header.baseHeader.reliableControl.baseHeader.opcode-322",
        "ReliablecontrolBaseHeaderReserved": "metaRoce.header.baseHeader.reliableControl.baseHeader.reserved-323",
        "ReliablecontrolBaseHeaderVersion": "metaRoce.header.baseHeader.reliableControl.baseHeader.version-324",
        "ReliablecontrolBaseHeaderFlowId": "metaRoce.header.baseHeader.reliableControl.baseHeader.flowId-325",
        "ReliablecontrolBaseHeaderDestinationQp": "metaRoce.header.baseHeader.reliableControl.baseHeader.destinationQp-326",
        "ReliablecontrolBaseHeaderSourceQp": "metaRoce.header.baseHeader.reliableControl.baseHeader.sourceQp-327",
        "ReliablecontrolMethFsn": "metaRoce.header.baseHeader.reliableControl.meth.fsn-328",
        "ReliablecontrolMethUna": "metaRoce.header.baseHeader.reliableControl.meth.una-329",
        "ReliablecontrolMethTag": "metaRoce.header.baseHeader.reliableControl.meth.tag-330",
        "ReliablecontrolMethAckRequest": "metaRoce.header.baseHeader.reliableControl.meth.ackRequest-331",
        "ReliablecontrolMethRetransmission": "metaRoce.header.baseHeader.reliableControl.meth.retransmission-332",
        "ReliablecontrolMethTimeout": "metaRoce.header.baseHeader.reliableControl.meth.timeout-333",
        "ReliablecontrolMethReserved": "metaRoce.header.baseHeader.reliableControl.meth.reserved-334",
        "ReliablecontrolMethPadding": "metaRoce.header.baseHeader.reliableControl.meth.padding-335",
        "ReliablecontrolMethPosn": "metaRoce.header.baseHeader.reliableControl.meth.posn-336",
        "ReliablecontrolMethCsn": "metaRoce.header.baseHeader.reliableControl.meth.csn-337",
        "ReliablecontrolMethMsn": "metaRoce.header.baseHeader.reliableControl.meth.msn-338",
        "ReliablecontrolMethRateHints": "metaRoce.header.baseHeader.reliableControl.meth.rateHints-339",
        "ReliablecontrolMethTransmitTimestamp": "metaRoce.header.baseHeader.reliableControl.meth.transmitTimestamp-340",
        "ControlControlType": "metaRoce.header.baseHeader.reliableControl.control.controlType-341",
        "ControlResponseIdentifier": "metaRoce.header.baseHeader.reliableControl.control.responseIdentifier-342",
        "ControlControlTimestamp": "metaRoce.header.baseHeader.reliableControl.control.controlTimestamp-343",
        "UnreliablecontrolBaseHeaderOpcode": "metaRoce.header.baseHeader.unreliableControl.baseHeader.opcode-344",
        "UnreliablecontrolBaseHeaderReserved": "metaRoce.header.baseHeader.unreliableControl.baseHeader.reserved-345",
        "UnreliablecontrolBaseHeaderVersion": "metaRoce.header.baseHeader.unreliableControl.baseHeader.version-346",
        "UnreliablecontrolBaseHeaderFlowId": "metaRoce.header.baseHeader.unreliableControl.baseHeader.flowId-347",
        "UnreliablecontrolBaseHeaderDestinationQp": "metaRoce.header.baseHeader.unreliableControl.baseHeader.destinationQp-348",
        "UnreliablecontrolBaseHeaderSourceQp": "metaRoce.header.baseHeader.unreliableControl.baseHeader.sourceQp-349",
        "UnreliablecontrolControlControlType": "metaRoce.header.baseHeader.unreliableControl.control.controlType-350",
        "UnreliablecontrolControlResponseIdentifier": "metaRoce.header.baseHeader.unreliableControl.control.responseIdentifier-351",
        "ControlTransmitTimestamp": "metaRoce.header.baseHeader.unreliableControl.control.transmitTimestamp-352",
    }

    def __init__(self, parent, list_op=False):
        super(MetaRoce, self).__init__(parent, list_op)

    @property
    def BaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xC0
        Value Format: hex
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

    @property
    def SendwithimmediateBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xC1
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateBaseHeaderOpcode"]),
        )

    @property
    def SendwithimmediateBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithimmediateBaseHeaderReserved"]
            ),
        )

    @property
    def SendwithimmediateBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithimmediateBaseHeaderVersion"]
            ),
        )

    @property
    def SendwithimmediateBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateBaseHeaderFlowId"]),
        )

    @property
    def SendwithimmediateBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithimmediateBaseHeaderDestinationQp"]
            ),
        )

    @property
    def SendwithimmediateBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithimmediateBaseHeaderSourceQp"]
            ),
        )

    @property
    def SendwithimmediateMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethFsn"])
        )

    @property
    def SendwithimmediateMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethUna"])
        )

    @property
    def SendwithimmediateMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethTag"])
        )

    @property
    def SendwithimmediateMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethAckRequest"]),
        )

    @property
    def SendwithimmediateMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithimmediateMethRetransmission"]
            ),
        )

    @property
    def SendwithimmediateMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethTimeout"])
        )

    @property
    def SendwithimmediateMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethReserved"]),
        )

    @property
    def SendwithimmediateMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethPadding"])
        )

    @property
    def SendwithimmediateMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethPosn"])
        )

    @property
    def SendwithimmediateMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethCsn"])
        )

    @property
    def SendwithimmediateMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethMsn"])
        )

    @property
    def SendwithimmediateMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithimmediateMethRateHints"]),
        )

    @property
    def SendwithimmediateMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithimmediateMethTransmitTimestamp"]
            ),
        )

    @property
    def ImmDtImmediateData(self):
        """
        Display Name: Immediate Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ImmDtImmediateData"])
        )

    @property
    def WritewithimmediateBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xC2
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateBaseHeaderOpcode"]
            ),
        )

    @property
    def WritewithimmediateBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateBaseHeaderReserved"]
            ),
        )

    @property
    def WritewithimmediateBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateBaseHeaderVersion"]
            ),
        )

    @property
    def WritewithimmediateBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateBaseHeaderFlowId"]
            ),
        )

    @property
    def WritewithimmediateBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateBaseHeaderDestinationQp"]
            ),
        )

    @property
    def WritewithimmediateBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateBaseHeaderSourceQp"]
            ),
        )

    @property
    def WritewithimmediateMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethFsn"])
        )

    @property
    def WritewithimmediateMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethUna"])
        )

    @property
    def WritewithimmediateMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethTag"])
        )

    @property
    def WritewithimmediateMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethAckRequest"]),
        )

    @property
    def WritewithimmediateMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateMethRetransmission"]
            ),
        )

    @property
    def WritewithimmediateMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethTimeout"]),
        )

    @property
    def WritewithimmediateMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethReserved"]),
        )

    @property
    def WritewithimmediateMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethPadding"]),
        )

    @property
    def WritewithimmediateMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethPosn"])
        )

    @property
    def WritewithimmediateMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethCsn"])
        )

    @property
    def WritewithimmediateMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethMsn"])
        )

    @property
    def WritewithimmediateMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediateMethRateHints"]),
        )

    @property
    def WritewithimmediateMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateMethTransmitTimestamp"]
            ),
        )

    @property
    def RethMessageAddress(self):
        """
        Display Name: Message Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RethMessageAddress"])
        )

    @property
    def RethRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RethRKey"]))

    @property
    def RethMessageLength(self):
        """
        Display Name: Message Length
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RethMessageLength"])
        )

    @property
    def WritewithimmediateImmDtImmediateData(self):
        """
        Display Name: Immediate Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediateImmDtImmediateData"]
            ),
        )

    @property
    def SendwithinvalidateBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xC3
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithinvalidateBaseHeaderOpcode"]
            ),
        )

    @property
    def SendwithinvalidateBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithinvalidateBaseHeaderReserved"]
            ),
        )

    @property
    def SendwithinvalidateBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithinvalidateBaseHeaderVersion"]
            ),
        )

    @property
    def SendwithinvalidateBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithinvalidateBaseHeaderFlowId"]
            ),
        )

    @property
    def SendwithinvalidateBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithinvalidateBaseHeaderDestinationQp"]
            ),
        )

    @property
    def SendwithinvalidateBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithinvalidateBaseHeaderSourceQp"]
            ),
        )

    @property
    def SendwithinvalidateMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethFsn"])
        )

    @property
    def SendwithinvalidateMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethUna"])
        )

    @property
    def SendwithinvalidateMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethTag"])
        )

    @property
    def SendwithinvalidateMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethAckRequest"]),
        )

    @property
    def SendwithinvalidateMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithinvalidateMethRetransmission"]
            ),
        )

    @property
    def SendwithinvalidateMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethTimeout"]),
        )

    @property
    def SendwithinvalidateMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethReserved"]),
        )

    @property
    def SendwithinvalidateMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethPadding"]),
        )

    @property
    def SendwithinvalidateMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethPosn"])
        )

    @property
    def SendwithinvalidateMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethCsn"])
        )

    @property
    def SendwithinvalidateMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethMsn"])
        )

    @property
    def SendwithinvalidateMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendwithinvalidateMethRateHints"]),
        )

    @property
    def SendwithinvalidateMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SendwithinvalidateMethTransmitTimestamp"]
            ),
        )

    @property
    def IethRKey(self):
        """
        Display Name: R Key to Invalidate
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["IethRKey"]))

    @property
    def SendlastBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xC4
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastBaseHeaderOpcode"])
        )

    @property
    def SendlastBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastBaseHeaderReserved"])
        )

    @property
    def SendlastBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastBaseHeaderVersion"])
        )

    @property
    def SendlastBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastBaseHeaderFlowId"])
        )

    @property
    def SendlastBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendlastBaseHeaderDestinationQp"]),
        )

    @property
    def SendlastBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastBaseHeaderSourceQp"])
        )

    @property
    def SendlastMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethFsn"])
        )

    @property
    def SendlastMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethUna"])
        )

    @property
    def SendlastMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethTag"])
        )

    @property
    def SendlastMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethAckRequest"])
        )

    @property
    def SendlastMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethRetransmission"])
        )

    @property
    def SendlastMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethTimeout"])
        )

    @property
    def SendlastMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethReserved"])
        )

    @property
    def SendlastMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethPadding"])
        )

    @property
    def SendlastMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethPosn"])
        )

    @property
    def SendlastMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethCsn"])
        )

    @property
    def SendlastMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethMsn"])
        )

    @property
    def SendlastMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SendlastMethRateHints"])
        )

    @property
    def SendlastMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SendlastMethTransmitTimestamp"]),
        )

    @property
    def WriteBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xC6
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteBaseHeaderOpcode"])
        )

    @property
    def WriteBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteBaseHeaderReserved"])
        )

    @property
    def WriteBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteBaseHeaderVersion"])
        )

    @property
    def WriteBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteBaseHeaderFlowId"])
        )

    @property
    def WriteBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteBaseHeaderDestinationQp"])
        )

    @property
    def WriteBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteBaseHeaderSourceQp"])
        )

    @property
    def WriteMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["WriteMethFsn"]))

    @property
    def WriteMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["WriteMethUna"]))

    @property
    def WriteMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["WriteMethTag"]))

    @property
    def WriteMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteMethAckRequest"])
        )

    @property
    def WriteMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteMethRetransmission"])
        )

    @property
    def WriteMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteMethTimeout"])
        )

    @property
    def WriteMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteMethReserved"])
        )

    @property
    def WriteMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteMethPadding"])
        )

    @property
    def WriteMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["WriteMethPosn"]))

    @property
    def WriteMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["WriteMethCsn"]))

    @property
    def WriteMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["WriteMethMsn"]))

    @property
    def WriteMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteMethRateHints"])
        )

    @property
    def WriteMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteMethTransmitTimestamp"])
        )

    @property
    def WriteRethMessageAddress(self):
        """
        Display Name: Message Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteRethMessageAddress"])
        )

    @property
    def WriteRethRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["WriteRethRKey"]))

    @property
    def WriteRethMessageLength(self):
        """
        Display Name: Message Length
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["WriteRethMessageLength"])
        )

    @property
    def WritewithimmediatenonfinalBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xC7
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalBaseHeaderOpcode"]
            ),
        )

    @property
    def WritewithimmediatenonfinalBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalBaseHeaderReserved"]
            ),
        )

    @property
    def WritewithimmediatenonfinalBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalBaseHeaderVersion"]
            ),
        )

    @property
    def WritewithimmediatenonfinalBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalBaseHeaderFlowId"]
            ),
        )

    @property
    def WritewithimmediatenonfinalBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalBaseHeaderDestinationQp"]
            ),
        )

    @property
    def WritewithimmediatenonfinalBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalBaseHeaderSourceQp"]
            ),
        )

    @property
    def WritewithimmediatenonfinalMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediatenonfinalMethFsn"]),
        )

    @property
    def WritewithimmediatenonfinalMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediatenonfinalMethUna"]),
        )

    @property
    def WritewithimmediatenonfinalMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediatenonfinalMethTag"]),
        )

    @property
    def WritewithimmediatenonfinalMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalMethAckRequest"]
            ),
        )

    @property
    def WritewithimmediatenonfinalMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalMethRetransmission"]
            ),
        )

    @property
    def WritewithimmediatenonfinalMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalMethTimeout"]
            ),
        )

    @property
    def WritewithimmediatenonfinalMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalMethReserved"]
            ),
        )

    @property
    def WritewithimmediatenonfinalMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalMethPadding"]
            ),
        )

    @property
    def WritewithimmediatenonfinalMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalMethPosn"]
            ),
        )

    @property
    def WritewithimmediatenonfinalMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediatenonfinalMethCsn"]),
        )

    @property
    def WritewithimmediatenonfinalMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["WritewithimmediatenonfinalMethMsn"]),
        )

    @property
    def WritewithimmediatenonfinalMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalMethRateHints"]
            ),
        )

    @property
    def WritewithimmediatenonfinalMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalMethTransmitTimestamp"]
            ),
        )

    @property
    def WritewithimmediatenonfinalRethMessageAddress(self):
        """
        Display Name: Message Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalRethMessageAddress"]
            ),
        )

    @property
    def WritewithimmediatenonfinalRethRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalRethRKey"]
            ),
        )

    @property
    def WritewithimmediatenonfinalRethMessageLength(self):
        """
        Display Name: Message Length
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["WritewithimmediatenonfinalRethMessageLength"]
            ),
        )

    @property
    def ReadrequestBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xCC
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestBaseHeaderOpcode"])
        )

    @property
    def ReadrequestBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestBaseHeaderReserved"]),
        )

    @property
    def ReadrequestBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestBaseHeaderVersion"])
        )

    @property
    def ReadrequestBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestBaseHeaderFlowId"])
        )

    @property
    def ReadrequestBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestBaseHeaderDestinationQp"]
            ),
        )

    @property
    def ReadrequestBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestBaseHeaderSourceQp"]),
        )

    @property
    def ReadrequestMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethFsn"])
        )

    @property
    def ReadrequestMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethUna"])
        )

    @property
    def ReadrequestMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethTag"])
        )

    @property
    def ReadrequestMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethAckRequest"])
        )

    @property
    def ReadrequestMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethRetransmission"]),
        )

    @property
    def ReadrequestMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethTimeout"])
        )

    @property
    def ReadrequestMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethReserved"])
        )

    @property
    def ReadrequestMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethPadding"])
        )

    @property
    def ReadrequestMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethPosn"])
        )

    @property
    def ReadrequestMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethCsn"])
        )

    @property
    def ReadrequestMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethMsn"])
        )

    @property
    def ReadrequestMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethRateHints"])
        )

    @property
    def ReadrequestMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestMethTransmitTimestamp"]),
        )

    @property
    def ReadrequestRethMessageAddress(self):
        """
        Display Name: Message Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestRethMessageAddress"]),
        )

    @property
    def ReadrequestRethRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestRethRKey"])
        )

    @property
    def ReadrequestRethMessageLength(self):
        """
        Display Name: Message Length
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadrequestRethMessageLength"])
        )

    @property
    def ReadrequestwithimmediateBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xCD
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateBaseHeaderOpcode"]
            ),
        )

    @property
    def ReadrequestwithimmediateBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateBaseHeaderReserved"]
            ),
        )

    @property
    def ReadrequestwithimmediateBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateBaseHeaderVersion"]
            ),
        )

    @property
    def ReadrequestwithimmediateBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateBaseHeaderFlowId"]
            ),
        )

    @property
    def ReadrequestwithimmediateBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateBaseHeaderDestinationQp"]
            ),
        )

    @property
    def ReadrequestwithimmediateBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateBaseHeaderSourceQp"]
            ),
        )

    @property
    def ReadrequestwithimmediateMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestwithimmediateMethFsn"]),
        )

    @property
    def ReadrequestwithimmediateMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestwithimmediateMethUna"]),
        )

    @property
    def ReadrequestwithimmediateMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestwithimmediateMethTag"]),
        )

    @property
    def ReadrequestwithimmediateMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateMethAckRequest"]
            ),
        )

    @property
    def ReadrequestwithimmediateMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateMethRetransmission"]
            ),
        )

    @property
    def ReadrequestwithimmediateMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateMethTimeout"]
            ),
        )

    @property
    def ReadrequestwithimmediateMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateMethReserved"]
            ),
        )

    @property
    def ReadrequestwithimmediateMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateMethPadding"]
            ),
        )

    @property
    def ReadrequestwithimmediateMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestwithimmediateMethPosn"]),
        )

    @property
    def ReadrequestwithimmediateMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestwithimmediateMethCsn"]),
        )

    @property
    def ReadrequestwithimmediateMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestwithimmediateMethMsn"]),
        )

    @property
    def ReadrequestwithimmediateMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateMethRateHints"]
            ),
        )

    @property
    def ReadrequestwithimmediateMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateMethTransmitTimestamp"]
            ),
        )

    @property
    def ReadrequestwithimmediateRethMessageAddress(self):
        """
        Display Name: Message Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateRethMessageAddress"]
            ),
        )

    @property
    def ReadrequestwithimmediateRethRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadrequestwithimmediateRethRKey"]),
        )

    @property
    def ReadrequestwithimmediateRethMessageLength(self):
        """
        Display Name: Message Length
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateRethMessageLength"]
            ),
        )

    @property
    def ReadrequestwithimmediateImmDtImmediateData(self):
        """
        Display Name: Immediate Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadrequestwithimmediateImmDtImmediateData"]
            ),
        )

    @property
    def ReadresponseBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xCF
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseBaseHeaderOpcode"])
        )

    @property
    def ReadresponseBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadresponseBaseHeaderReserved"]),
        )

    @property
    def ReadresponseBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadresponseBaseHeaderVersion"]),
        )

    @property
    def ReadresponseBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseBaseHeaderFlowId"])
        )

    @property
    def ReadresponseBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReadresponseBaseHeaderDestinationQp"]
            ),
        )

    @property
    def ReadresponseBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadresponseBaseHeaderSourceQp"]),
        )

    @property
    def ReadresponseMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethFsn"])
        )

    @property
    def ReadresponseMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethUna"])
        )

    @property
    def ReadresponseMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethTag"])
        )

    @property
    def ReadresponseMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethAckRequest"])
        )

    @property
    def ReadresponseMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethRetransmission"]),
        )

    @property
    def ReadresponseMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethTimeout"])
        )

    @property
    def ReadresponseMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethReserved"])
        )

    @property
    def ReadresponseMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethPadding"])
        )

    @property
    def ReadresponseMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethPosn"])
        )

    @property
    def ReadresponseMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethCsn"])
        )

    @property
    def ReadresponseMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethMsn"])
        )

    @property
    def ReadresponseMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethRateHints"])
        )

    @property
    def ReadresponseMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReadresponseMethTransmitTimestamp"]),
        )

    @property
    def RnrcancelBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xD0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrcancelBaseHeaderOpcode"])
        )

    @property
    def RnrcancelBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrcancelBaseHeaderReserved"])
        )

    @property
    def RnrcancelBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrcancelBaseHeaderVersion"])
        )

    @property
    def RnrcancelBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrcancelBaseHeaderFlowId"])
        )

    @property
    def RnrcancelBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["RnrcancelBaseHeaderDestinationQp"]),
        )

    @property
    def RnrcancelBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrcancelBaseHeaderSourceQp"])
        )

    @property
    def RnrCancelFlowsAvailable(self):
        """
        Display Name: Flows Available
        Default Value: 1
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelFlowsAvailable"])
        )

    @property
    def RnrCancelTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelTag"]))

    @property
    def RnrCancelPostedCsn(self):
        """
        Display Name: Posted CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelPostedCsn"])
        )

    @property
    def RnrCancelReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelReserved"])
        )

    @property
    def RnrCancelRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrCancelRateHints"])
        )

    @property
    def SelectiveackBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xD1
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SelectiveackBaseHeaderOpcode"])
        )

    @property
    def SelectiveackBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SelectiveackBaseHeaderReserved"]),
        )

    @property
    def SelectiveackBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SelectiveackBaseHeaderVersion"]),
        )

    @property
    def SelectiveackBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SelectiveackBaseHeaderFlowId"])
        )

    @property
    def SelectiveackBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["SelectiveackBaseHeaderDestinationQp"]
            ),
        )

    @property
    def SelectiveackBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["SelectiveackBaseHeaderSourceQp"]),
        )

    @property
    def SaethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethReserved"]))

    @property
    def SaethCnp(self):
        """
        Display Name: CNP: CE Count
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethCnp"]))

    @property
    def SaethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethTag"]))

    @property
    def SaethCumulativeFsn(self):
        """
        Display Name: Cumulative FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethCumulativeFsn"])
        )

    @property
    def SaethMaxFsn(self):
        """
        Display Name: Max FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethMaxFsn"]))

    @property
    def SaethAckStatusType(self):
        """
        Display Name: Ack Status Type
        Default Value: 0
        Value Format: decimal
        Available enum values: ACK / SACK (000), 0, HRNR-NAK (001), 1, BRNR-NAK (010), 2, Error NAK (011), 3
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethAckStatusType"])
        )

    @property
    def SaethAckStatusDetail(self):
        """
        Display Name: Ack Status Detail / Backoff
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethAckStatusDetail"])
        )

    @property
    def SelectiveackSaethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SelectiveackSaethReserved"])
        )

    @property
    def SaethCdmsn(self):
        """
        Display Name: CDMSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["SaethCdmsn"]))

    @property
    def SaethActivePortSet(self):
        """
        Display Name: Active Port Set
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethActivePortSet"])
        )

    @property
    def SelectiveackSaethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SelectiveackSaethReserved"])
        )

    @property
    def SaethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethRateHints"])
        )

    @property
    def SaethEchoTimestamp(self):
        """
        Display Name: Echo Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["SaethEchoTimestamp"])
        )

    @property
    def FsnBitVectorFsnBitVector0(self):
        """
        Display Name: FSN Bit Vector [31:0]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector0"])
        )

    @property
    def FsnBitVectorFsnBitVector1(self):
        """
        Display Name: FSN Bit Vector [63:32]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector1"])
        )

    @property
    def FsnBitVectorFsnBitVector2(self):
        """
        Display Name: FSN Bit Vector [95:64]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector2"])
        )

    @property
    def FsnBitVectorFsnBitVector3(self):
        """
        Display Name: FSN Bit Vector [127:96]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector3"])
        )

    @property
    def FsnBitVectorFsnBitVector4(self):
        """
        Display Name: FSN Bit Vector [159:128]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector4"])
        )

    @property
    def FsnBitVectorFsnBitVector5(self):
        """
        Display Name: FSN Bit Vector [191:160]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector5"])
        )

    @property
    def FsnBitVectorFsnBitVector6(self):
        """
        Display Name: FSN Bit Vector [223:192]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector6"])
        )

    @property
    def FsnBitVectorFsnBitVector7(self):
        """
        Display Name: FSN Bit Vector [255:224]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FsnBitVectorFsnBitVector7"])
        )

    @property
    def RnrBitVectorRnrBitVector0(self):
        """
        Display Name: RNR Bit Vector [31:0]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector0"])
        )

    @property
    def RnrBitVectorRnrBitVector1(self):
        """
        Display Name: RNR Bit Vector [63:32]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector1"])
        )

    @property
    def RnrBitVectorRnrBitVector2(self):
        """
        Display Name: RNR Bit Vector [95:64]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector2"])
        )

    @property
    def RnrBitVectorRnrBitVector3(self):
        """
        Display Name: RNR Bit Vector [127:96]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector3"])
        )

    @property
    def RnrBitVectorRnrBitVector4(self):
        """
        Display Name: RNR Bit Vector [159:128]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector4"])
        )

    @property
    def RnrBitVectorRnrBitVector5(self):
        """
        Display Name: RNR Bit Vector [191:160]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector5"])
        )

    @property
    def RnrBitVectorRnrBitVector6(self):
        """
        Display Name: RNR Bit Vector [223:192]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector6"])
        )

    @property
    def RnrBitVectorRnrBitVector7(self):
        """
        Display Name: RNR Bit Vector [255:224]
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["RnrBitVectorRnrBitVector7"])
        )

    @property
    def AtomicackBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xD2
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackBaseHeaderOpcode"])
        )

    @property
    def AtomicackBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackBaseHeaderReserved"])
        )

    @property
    def AtomicackBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackBaseHeaderVersion"])
        )

    @property
    def AtomicackBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackBaseHeaderFlowId"])
        )

    @property
    def AtomicackBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["AtomicackBaseHeaderDestinationQp"]),
        )

    @property
    def AtomicackBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackBaseHeaderSourceQp"])
        )

    @property
    def AtomicackMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethFsn"])
        )

    @property
    def AtomicackMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethUna"])
        )

    @property
    def AtomicackMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethTag"])
        )

    @property
    def AtomicackMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethAckRequest"])
        )

    @property
    def AtomicackMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethRetransmission"])
        )

    @property
    def AtomicackMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethTimeout"])
        )

    @property
    def AtomicackMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethReserved"])
        )

    @property
    def AtomicackMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethPadding"])
        )

    @property
    def AtomicackMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethPosn"])
        )

    @property
    def AtomicackMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethCsn"])
        )

    @property
    def AtomicackMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethMsn"])
        )

    @property
    def AtomicackMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicackMethRateHints"])
        )

    @property
    def AtomicackMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["AtomicackMethTransmitTimestamp"]),
        )

    @property
    def AtomicAckEthOriginalRemoteData(self):
        """
        Display Name: Original Remote Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["AtomicAckEthOriginalRemoteData"]),
        )

    @property
    def FetchaddBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xD4
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddBaseHeaderOpcode"])
        )

    @property
    def FetchaddBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddBaseHeaderReserved"])
        )

    @property
    def FetchaddBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddBaseHeaderVersion"])
        )

    @property
    def FetchaddBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddBaseHeaderFlowId"])
        )

    @property
    def FetchaddBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["FetchaddBaseHeaderDestinationQp"]),
        )

    @property
    def FetchaddBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddBaseHeaderSourceQp"])
        )

    @property
    def FetchaddMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethFsn"])
        )

    @property
    def FetchaddMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethUna"])
        )

    @property
    def FetchaddMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethTag"])
        )

    @property
    def FetchaddMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethAckRequest"])
        )

    @property
    def FetchaddMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethRetransmission"])
        )

    @property
    def FetchaddMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethTimeout"])
        )

    @property
    def FetchaddMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethReserved"])
        )

    @property
    def FetchaddMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethPadding"])
        )

    @property
    def FetchaddMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethPosn"])
        )

    @property
    def FetchaddMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethCsn"])
        )

    @property
    def FetchaddMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethMsn"])
        )

    @property
    def FetchaddMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["FetchaddMethRateHints"])
        )

    @property
    def FetchaddMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["FetchaddMethTransmitTimestamp"]),
        )

    @property
    def AtomicEthVirtualAddress(self):
        """
        Display Name: Virtual Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthVirtualAddress"])
        )

    @property
    def AtomicEthRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthRKey"]))

    @property
    def AtomicEthSwapOrAddData(self):
        """
        Display Name: Swap or Add Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthSwapOrAddData"])
        )

    @property
    def AtomicEthCompareData(self):
        """
        Display Name: Compare Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthCompareData"])
        )

    @property
    def CompareswapBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xD5
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapBaseHeaderOpcode"])
        )

    @property
    def CompareswapBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["CompareswapBaseHeaderReserved"]),
        )

    @property
    def CompareswapBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapBaseHeaderVersion"])
        )

    @property
    def CompareswapBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapBaseHeaderFlowId"])
        )

    @property
    def CompareswapBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["CompareswapBaseHeaderDestinationQp"]
            ),
        )

    @property
    def CompareswapBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["CompareswapBaseHeaderSourceQp"]),
        )

    @property
    def CompareswapMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethFsn"])
        )

    @property
    def CompareswapMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethUna"])
        )

    @property
    def CompareswapMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethTag"])
        )

    @property
    def CompareswapMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethAckRequest"])
        )

    @property
    def CompareswapMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["CompareswapMethRetransmission"]),
        )

    @property
    def CompareswapMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethTimeout"])
        )

    @property
    def CompareswapMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethReserved"])
        )

    @property
    def CompareswapMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethPadding"])
        )

    @property
    def CompareswapMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethPosn"])
        )

    @property
    def CompareswapMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethCsn"])
        )

    @property
    def CompareswapMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethMsn"])
        )

    @property
    def CompareswapMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapMethRateHints"])
        )

    @property
    def CompareswapMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["CompareswapMethTransmitTimestamp"]),
        )

    @property
    def CompareswapAtomicEthVirtualAddress(self):
        """
        Display Name: Virtual Address
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["CompareswapAtomicEthVirtualAddress"]
            ),
        )

    @property
    def CompareswapAtomicEthRKey(self):
        """
        Display Name: R Key
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["CompareswapAtomicEthRKey"])
        )

    @property
    def AtomicEthSwapData(self):
        """
        Display Name: Swap Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["AtomicEthSwapData"])
        )

    @property
    def CompareswapAtomicEthCompareData(self):
        """
        Display Name: Compare Data
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["CompareswapAtomicEthCompareData"]),
        )

    @property
    def ReliablecontrolBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xDE
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolBaseHeaderOpcode"]),
        )

    @property
    def ReliablecontrolBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolBaseHeaderReserved"]),
        )

    @property
    def ReliablecontrolBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolBaseHeaderVersion"]),
        )

    @property
    def ReliablecontrolBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolBaseHeaderFlowId"]),
        )

    @property
    def ReliablecontrolBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReliablecontrolBaseHeaderDestinationQp"]
            ),
        )

    @property
    def ReliablecontrolBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolBaseHeaderSourceQp"]),
        )

    @property
    def ReliablecontrolMethFsn(self):
        """
        Display Name: FSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethFsn"])
        )

    @property
    def ReliablecontrolMethUna(self):
        """
        Display Name: UNA
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethUna"])
        )

    @property
    def ReliablecontrolMethTag(self):
        """
        Display Name: Tag
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethTag"])
        )

    @property
    def ReliablecontrolMethAckRequest(self):
        """
        Display Name: Ack Request
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethAckRequest"]),
        )

    @property
    def ReliablecontrolMethRetransmission(self):
        """
        Display Name: Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethRetransmission"]),
        )

    @property
    def ReliablecontrolMethTimeout(self):
        """
        Display Name: Timeout Retransmission
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethTimeout"])
        )

    @property
    def ReliablecontrolMethReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethReserved"])
        )

    @property
    def ReliablecontrolMethPadding(self):
        """
        Display Name: Padding
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethPadding"])
        )

    @property
    def ReliablecontrolMethPosn(self):
        """
        Display Name: POSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethPosn"])
        )

    @property
    def ReliablecontrolMethCsn(self):
        """
        Display Name: CSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethCsn"])
        )

    @property
    def ReliablecontrolMethMsn(self):
        """
        Display Name: MSN
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethMsn"])
        )

    @property
    def ReliablecontrolMethRateHints(self):
        """
        Display Name: Rate Hints
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ReliablecontrolMethRateHints"])
        )

    @property
    def ReliablecontrolMethTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["ReliablecontrolMethTransmitTimestamp"]
            ),
        )

    @property
    def ControlControlType(self):
        """
        Display Name: Control Type
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ControlControlType"])
        )

    @property
    def ControlResponseIdentifier(self):
        """
        Display Name: Response Identifier
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ControlResponseIdentifier"])
        )

    @property
    def ControlControlTimestamp(self):
        """
        Display Name: Control Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ControlControlTimestamp"])
        )

    @property
    def UnreliablecontrolBaseHeaderOpcode(self):
        """
        Display Name: Opcode
        Default Value: 0xDF
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["UnreliablecontrolBaseHeaderOpcode"]),
        )

    @property
    def UnreliablecontrolBaseHeaderReserved(self):
        """
        Display Name: Reserved
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["UnreliablecontrolBaseHeaderReserved"]
            ),
        )

    @property
    def UnreliablecontrolBaseHeaderVersion(self):
        """
        Display Name: Version
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["UnreliablecontrolBaseHeaderVersion"]
            ),
        )

    @property
    def UnreliablecontrolBaseHeaderFlowId(self):
        """
        Display Name: Flow ID
        Default Value: 0
        Value Format: decimal
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(self._SDM_ATT_MAP["UnreliablecontrolBaseHeaderFlowId"]),
        )

    @property
    def UnreliablecontrolBaseHeaderDestinationQp(self):
        """
        Display Name: Destination QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["UnreliablecontrolBaseHeaderDestinationQp"]
            ),
        )

    @property
    def UnreliablecontrolBaseHeaderSourceQp(self):
        """
        Display Name: Source QP
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["UnreliablecontrolBaseHeaderSourceQp"]
            ),
        )

    @property
    def UnreliablecontrolControlControlType(self):
        """
        Display Name: Control Type
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["UnreliablecontrolControlControlType"]
            ),
        )

    @property
    def UnreliablecontrolControlResponseIdentifier(self):
        """
        Display Name: Response Identifier
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self,
            self._get_attribute(
                self._SDM_ATT_MAP["UnreliablecontrolControlResponseIdentifier"]
            ),
        )

    @property
    def ControlTransmitTimestamp(self):
        """
        Display Name: Transmit Timestamp
        Default Value: 0
        Value Format: hex
        """
        from ixnetwork_restpy.multivalue import Multivalue

        return Multivalue(
            self, self._get_attribute(self._SDM_ATT_MAP["ControlTransmitTimestamp"])
        )

    def add(self):
        return self._create(self._map_locals(self._SDM_ATT_MAP, locals()))
