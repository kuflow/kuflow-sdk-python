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

from temporalio.exceptions import ApplicationError

from kuflow_rest import models as models_rest
from kuflow_temporal_common import KuFlowFailureType

from . import models as models_temporal


def validate_retrieve_principal_request(
    request: models_temporal.PrincipalRetrieveRequest,
) -> None:
    if not request.principal_id:
        raise ApplicationError(
            "'principal_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )


def validate_retrieve_tenant_user_request(
    request: models_temporal.TenantUserRetrieveRequest,
) -> None:
    if not request.tenant_user_id:
        raise ApplicationError(
            "'tenant_user_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )


def validate_retrieve_process_request(
    request: models_temporal.ProcessRetrieveRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )


def validate_process_delete_request(
    request: models_temporal.ProcessDeleteRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_entity_update_request(
    request: models_temporal.ProcessEntityUpdateRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.entity:
        raise ApplicationError(
            "'entity' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_entity_patch_request(
    request: models_temporal.ProcessEntityPatchRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.json_patch:
        raise ApplicationError(
            "'json_patch' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_metadata_update_request(
    request: models_temporal.ProcessMetadataUpdateRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.metadata:
        raise ApplicationError(
            "'metadata' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_metadata_patch_request(
    request: models_temporal.ProcessMetadataPatchRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.json_patch:
        raise ApplicationError(
            "'json_patch' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_initiator_change_request(
    request: models_temporal.ProcessInitiatorChangeRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.initiator_id and not request.initiator_email:
        raise ApplicationError(
            "'initiator_id' or 'initiator_email' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_action_create_request(
    request: models_temporal.ProcessActionCreateRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.process_action_definition_code:
        raise ApplicationError(
            "'process_action_definition_code' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_action_retrieve_request(
    request: models_temporal.ProcessActionRetrieveRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.process_action_id:
        raise ApplicationError(
            "'process_action_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_action_cancel_request(
    request: models_temporal.ProcessActionCancelRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.process_action_id:
        raise ApplicationError(
            "'process_action_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_item_retrieve_request(
    request: models_temporal.ProcessItemRetrieveRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )


def validate_process_item_create_request(
    request: models_temporal.ProcessItemCreateRequest,
) -> None:
    if not request.id:
        raise ApplicationError(
            "'id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.type:
        raise ApplicationError(
            "'type' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if request.type is models_rest.ProcessItemType.TASK:
        if not request.process_item_definition_code:
            raise ApplicationError(
                "'process_item_definition_code' is required",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )

    if request.type is models_rest.ProcessItemType.MESSAGE:
        if not request.message:
            raise ApplicationError(
                "'message' is required",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )

        if not request.message.text and not request.message.data:
            raise ApplicationError(
                "'message.text' and/or 'message.data' is required for message items",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )

        if request.message.data and not request.message.data_structure_data_definition_code:
            raise ApplicationError(
                "'message.dataStructureDataDefinitionCode' is required for message items when 'message.data' is set",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )

    if request.type is models_rest.ProcessItemType.THREAD:
        if not request.process_item_definition_code:
            raise ApplicationError(
                "'processItemDefinitionCode' is required for thread items",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )

        if request.process_item_thread_id:
            raise ApplicationError(
                "'process_item_thread_id' is not allowed for thread items, threads cannot be nested",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )


def validate_process_item_task_complete_request(
    request: models_temporal.ProcessItemTaskCompleteRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )


def validate_process_item_task_claim_request(
    request: models_temporal.ProcessItemTaskClaimRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )


def validate_process_item_task_assign_request(
    request: models_temporal.ProcessItemTaskAssignRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.owner_id and not request.owner_email:
        raise ApplicationError(
            "'owner_id' or 'owner_email' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_item_task_data_update_request(
    request: models_temporal.ProcessItemTaskDataUpdateRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.data:
        raise ApplicationError(
            "'data' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_item_task_data_patch_request(
    request: models_temporal.ProcessItemTaskDataPatchRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.json_patch:
        raise ApplicationError(
            "'json_patch' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_item_task_log_append_request(
    request: models_temporal.ProcessItemTaskLogAppendRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.level:
        raise ApplicationError(
            "'level' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.message:
        raise ApplicationError(
            "'message' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_item_task_context_data_update_request(
    request: models_temporal.ProcessItemTaskContextDataUpdateRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.data:
        raise ApplicationError(
            "'data' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_item_ai_assistance_generate_request(
    request: models_temporal.ProcessItemAiAssistanceGenerateRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )

    if not request.request_id:
        raise ApplicationError(
            "'request_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_process_item_ai_assistance_retrieve_request(
    request: models_temporal.ProcessItemAiAssistanceRetrieveRequest,
) -> None:
    if not request.process_item_id:
        raise ApplicationError(
            "'process_item_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )


def validate_process_items_cancel_request(
    request: models_temporal.ProcessItemsCancelRequest,
) -> None:
    if not request.process_id:
        raise ApplicationError(
            "'process_id' is required", type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE, non_retryable=True
        )


def validate_business_artifact_create_request(
    request: models_temporal.BusinessArtifactCreateRequest,
) -> None:
    if not request.business_artifact_definition_id and not request.business_artifact_definition_code:
        raise ApplicationError(
            "'business_artifact_definition_id' or 'business_artifact_definition_code' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if request.business_artifact_definition_code and not request.tenant_id:
        raise ApplicationError(
            "'tenant_id' is required when using 'business_artifact_definition_code'",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    # A code is only unique in its application
    if request.business_artifact_definition_code and not request.application_code:
        raise ApplicationError(
            "'application_code' is required when using 'business_artifact_definition_code'",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_retrieve_request(
    request: models_temporal.BusinessArtifactRetrieveRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_delete_request(
    request: models_temporal.BusinessArtifactDeleteRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_update_request(
    request: models_temporal.BusinessArtifactUpdateRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.data:
        raise ApplicationError(
            "'data' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_patch_request(
    request: models_temporal.BusinessArtifactPatchRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.json_patch:
        raise ApplicationError(
            "'json_patch' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_action_create_request(
    request: models_temporal.BusinessArtifactActionCreateRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.business_artifact_action_definition_code:
        raise ApplicationError(
            "'business_artifact_action_definition_code' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_action_retrieve_request(
    request: models_temporal.BusinessArtifactActionRetrieveRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.business_artifact_action_id:
        raise ApplicationError(
            "'business_artifact_action_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_action_cancel_request(
    request: models_temporal.BusinessArtifactActionCancelRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.business_artifact_action_id:
        raise ApplicationError(
            "'business_artifact_action_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_action_create_artifact_prepare_request(
    request: models_temporal.BusinessArtifactActionCreateArtifactPrepareRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.business_artifact_action_definition_code:
        raise ApplicationError(
            "'business_artifact_action_definition_code' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_action_start_process_prepare_request(
    request: models_temporal.BusinessArtifactActionStartProcessPrepareRequest,
) -> None:
    if not request.business_artifact_id:
        raise ApplicationError(
            "'business_artifact_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.business_artifact_action_definition_code:
        raise ApplicationError(
            "'business_artifact_action_definition_code' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_feed_item_create_request(
    request: models_temporal.BusinessArtifactFeedItemCreateRequest,
) -> None:
    if not request.id:
        raise ApplicationError(
            "'id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.type:
        raise ApplicationError(
            "'type' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.business_artifact_definition_id and not request.business_artifact_definition_code:
        raise ApplicationError(
            "'business_artifact_definition_id' or 'business_artifact_definition_code' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if request.business_artifact_definition_code and not request.tenant_id:
        raise ApplicationError(
            "'tenant_id' is required when using 'business_artifact_definition_code'",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    # A code is only unique in its application
    if request.business_artifact_definition_code and not request.application_code:
        raise ApplicationError(
            "'application_code' is required when using 'business_artifact_definition_code'",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if request.type == models_rest.BusinessArtifactFeedItemType.THREAD:
        if not request.thread or not request.thread.title:
            raise ApplicationError(
                "'thread.title' is required for thread items",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )

        if request.business_artifact_feed_item_thread_id:
            raise ApplicationError(
                "'business_artifact_feed_item_thread_id' is not allowed for thread items, threads cannot be nested",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )

    if request.type == models_rest.BusinessArtifactFeedItemType.MESSAGE:
        if not request.message or not request.message.text:
            raise ApplicationError(
                "'message.text' is required for message items",
                type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
                non_retryable=True,
            )


def validate_business_artifact_feed_item_retrieve_request(
    request: models_temporal.BusinessArtifactFeedItemRetrieveRequest,
) -> None:
    if not request.business_artifact_feed_item_id:
        raise ApplicationError(
            "'business_artifact_feed_item_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )


def validate_business_artifact_feed_item_update_request(
    request: models_temporal.BusinessArtifactFeedItemUpdateRequest,
) -> None:
    if not request.business_artifact_feed_item_id:
        raise ApplicationError(
            "'business_artifact_feed_item_id' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )

    if not request.thread and not request.message:
        raise ApplicationError(
            "'thread' or 'message' is required",
            type=KuFlowFailureType.ACTIVITIES_VALIDATION_FAILURE,
            non_retryable=True,
        )
