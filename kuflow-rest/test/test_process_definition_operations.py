#
# MIT License
#
# Copyright (c) 2022 KuFlow
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
#


import copy
import json
from urllib.parse import parse_qs, urlparse

from kuflow_rest import KuFlowRestClient, models
from kuflow_rest.operations import ProcessDefinitionOperations

from ._stubs import ENDPOINT, StubClientFactory, StubTransport


PROCESS_DEFINITION_ID = "5a0f6a3e-5a1b-4c4e-9a59-1e0b7c3a1d01"
VERSION_ID = "7d1c2b30-8e4f-4f6a-9c1d-2b3e4f5a6b01"
TENANT_ID_1 = "00a9f1d4-3698-45a4-951c-66a468846aad"
TENANT_ID_2 = "00a9f1d4-3698-45a4-951c-66a468846aae"
REVISION = "3f1c0b8e5d2a4c6e8f0a1b3c5d7e9f1a2b4c6d8e0f1a3b5c7d9e1f3a5b7c9d1e"
REVISION_DRY_RUN = "9e8d7c6b5a4f3e2d1c0b9a8f7e6d5c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d"

PROCESS_DEFINITION_PAGE_BODY = json.dumps(
    {
        "objectType": "PROCESS_DEFINITION_PAGE",
        "metadata": {"size": 25, "page": 0, "totalElements": 1, "totalPages": 1},
        "content": [
            {
                "id": PROCESS_DEFINITION_ID,
                "code": "EXPENSES",
                "name": "Expenses",
                "tenantId": TENANT_ID_1,
                "state": "PUBLISHED",
                "version": {"id": VERSION_ID, "state": "CURRENT"},
            }
        ],
    }
).encode()

PROCESS_DEFINITION = {
    "createdAt": "2026-11-20T10:00:00Z",
    "lastModifiedAt": "2026-11-20T11:00:00Z",
    "id": PROCESS_DEFINITION_ID,
    "code": "EXPENSES",
    "name": "Expenses",
    "tenantId": TENANT_ID_1,
    "state": "PUBLISHED",
    "version": {"id": VERSION_ID, "state": "DRAFT"},
    "revision": REVISION,
    "encrypted": False,
    "documentRetentionDays": 90,
    "workflowEngine": "SERVERLESS_WORKFLOW_V2",
    "workflowDefinition": {"document": {"dsl": "1.0.0", "name": "expenses"}},
    "rbacEntries": [],
    "actionDefinitions": [],
    "schedulers": [],
    "workflowCompleteRoles": ["PROCESS_DEFINITION_ADMINISTRATOR"],
    "structureDataDefinitionEntries": [
        {
            "id": "4e5f6071-0000-4000-8000-000000000001",
            "code": "EXPENSE",
            "name": "Expense",
            "jsonDefinition": {
                "type": "FORMIO",
                "schema": {"display": "form", "components": [{"key": "amount", "type": "number", "label": "Amount"}]},
            },
        }
    ],
    "processItemDefinitions": [
        {
            "id": "5f607182-0000-4000-8000-000000000001",
            "code": "APPROVE_EXPENSE",
            "name": "Approve the expense",
            "type": "TASK",
            "description": "Check the amount",
            "rbacEntries": [],
            "task": {"structureDataDefinitionCode": "EXPENSE"},
        }
    ],
}
PROCESS_DEFINITION_BODY = json.dumps(PROCESS_DEFINITION).encode()


def create_process_definition_operations(
    stub_client: StubClientFactory, status_code: int, content: bytes = b""
) -> tuple[ProcessDefinitionOperations, StubTransport]:
    kuflow_client, transport = stub_client(status_code=status_code, content=content)

    return ProcessDefinitionOperations(kuflow_client), transport


def create_dry_run_process_definition_body() -> bytes:
    process_definition = copy.deepcopy(PROCESS_DEFINITION)
    process_definition["revision"] = REVISION_DRY_RUN
    process_definition["structureDataDefinitionEntries"][0]["jsonDefinition"]["schema"]["components"][0]["label"] = (
        "Importe"
    )

    return json.dumps(process_definition).encode()


def test_given_a_kuflow_rest_client_when_created_then_exposes_the_process_definition_operations():
    client = KuFlowRestClient(client_id="client-id", client_secret="client-secret", endpoint=ENDPOINT)

    assert isinstance(client.process_definition, ProcessDefinitionOperations)


def test_given_filters_when_find_process_definitions_then_sends_them_as_query_params(stub_client):
    process_definition_operations, transport = create_process_definition_operations(
        stub_client, status_code=200, content=PROCESS_DEFINITION_PAGE_BODY
    )

    page = process_definition_operations.find_process_definitions(
        size=30,
        page=2,
        sort="name,asc",
        tenant_id=[TENANT_ID_1, TENANT_ID_2],
        process_definition_code=["EXPENSES", "HOLIDAYS"],
        state=[models.ProcessDefinitionState.PUBLISHED, "UNPUBLISHED"],
        name="vacation request",
    )

    request = transport.requests[0]
    query = parse_qs(urlparse(request.url).query)
    assert request.method == "GET"
    assert urlparse(request.url).path == urlparse(f"{ENDPOINT}/process-definitions").path
    assert query["size"] == ["30"]
    assert query["page"] == ["2"]
    assert query["sort"] == ["name,asc"]
    assert query["tenantId"] == [TENANT_ID_1, TENANT_ID_2]
    assert query["processDefinitionCode"] == ["EXPENSES", "HOLIDAYS"]
    assert query["state"] == ["PUBLISHED", "UNPUBLISHED"]
    assert query["name"] == ["vacation request"]
    assert isinstance(page, models.ProcessDefinitionPage)
    assert page.metadata.total_elements == 1
    assert page.content[0].code == "EXPENSES"
    assert page.content[0].version.state == models.ProcessDefinitionVersionState.CURRENT


def test_given_a_single_state_when_find_process_definitions_then_sends_it_as_a_list(stub_client):
    process_definition_operations, transport = create_process_definition_operations(
        stub_client, status_code=200, content=PROCESS_DEFINITION_PAGE_BODY
    )

    process_definition_operations.find_process_definitions(state="DRAFT", process_definition_code="EXPENSES")

    query = parse_qs(urlparse(transport.requests[0].url).query)
    assert query["state"] == ["DRAFT"]
    assert query["processDefinitionCode"] == ["EXPENSES"]


def test_given_a_process_definition_when_retrieve_process_definition_then_reads_its_document_retention_days(
    stub_client,
):
    process_definition_operations, transport = create_process_definition_operations(
        stub_client, status_code=200, content=PROCESS_DEFINITION_BODY
    )

    process_definition = process_definition_operations.retrieve_process_definition(PROCESS_DEFINITION_ID)

    assert transport.requests[0].method == "GET"
    assert transport.requests[0].url == f"{ENDPOINT}/process-definitions/{PROCESS_DEFINITION_ID}"
    assert isinstance(process_definition, models.ProcessDefinition)
    assert process_definition.id == PROCESS_DEFINITION_ID
    assert process_definition.version.state == models.ProcessDefinitionVersionState.DRAFT
    assert process_definition.revision == REVISION
    assert process_definition.document_retention_days == 90
    assert "document" in process_definition.workflow_definition
    expense = process_definition.structure_data_definition_entries[0]
    assert expense.json_definition.type == models.ProcessDefinitionFormType.FORMIO
    assert process_definition.process_item_definitions[0].type == models.ProcessItemDefinitionType.TASK


def test_given_a_process_definition_without_document_retention_when_retrieve_then_document_retention_days_is_none(
    stub_client,
):
    process_definition = copy.deepcopy(PROCESS_DEFINITION)
    del process_definition["documentRetentionDays"]
    process_definition_operations, _ = create_process_definition_operations(
        stub_client, status_code=200, content=json.dumps(process_definition).encode()
    )

    result = process_definition_operations.retrieve_process_definition(PROCESS_DEFINITION_ID)

    assert result.document_retention_days is None


def test_given_a_version_when_retrieve_process_definition_then_sends_the_version(stub_client):
    process_definition_operations, transport = create_process_definition_operations(
        stub_client, status_code=200, content=PROCESS_DEFINITION_BODY
    )

    process_definition = process_definition_operations.retrieve_process_definition(
        PROCESS_DEFINITION_ID, version=VERSION_ID
    )

    query = parse_qs(urlparse(transport.requests[0].url).query)
    assert query["version"] == [VERSION_ID]
    assert process_definition.version.id == VERSION_ID


def test_given_a_process_definition_that_was_read_when_update_it_with_dry_run_then_sends_it_and_dry_run(stub_client):
    process_definition = models.ProcessDefinition.deserialize(PROCESS_DEFINITION)
    process_definition_operations, transport = create_process_definition_operations(
        stub_client, status_code=200, content=create_dry_run_process_definition_body()
    )

    result = process_definition_operations.update_process_definition(
        PROCESS_DEFINITION_ID, process_definition, dry_run=True
    )

    request = transport.requests[0]
    query = parse_qs(urlparse(request.url).query)
    body = json.loads(request.content)
    assert request.method == "PUT"
    assert urlparse(request.url).path == urlparse(f"{ENDPOINT}/process-definitions/{PROCESS_DEFINITION_ID}").path
    assert query["dryRun"] == ["true"]
    assert body["revision"] == REVISION
    assert body["documentRetentionDays"] == 90
    assert body["structureDataDefinitionEntries"][0]["jsonDefinition"]["schema"]["components"][0]["key"] == "amount"
    assert result.revision == REVISION_DRY_RUN
    components = result.structure_data_definition_entries[0].json_definition.schema["components"]
    assert components[0]["label"] == "Importe"


def test_given_a_process_definition_that_was_read_when_update_it_then_dry_run_is_false(stub_client):
    process_definition = models.ProcessDefinition.deserialize(PROCESS_DEFINITION)
    process_definition_operations, transport = create_process_definition_operations(
        stub_client, status_code=200, content=PROCESS_DEFINITION_BODY
    )

    result = process_definition_operations.update_process_definition(PROCESS_DEFINITION_ID, process_definition)

    query = parse_qs(urlparse(transport.requests[0].url).query)
    assert transport.requests[0].method == "PUT"
    assert query["dryRun"] == ["false"]
    assert isinstance(result, models.ProcessDefinition)
