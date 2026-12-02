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


from typing import Any, Optional, Union

from .. import models as _models
from .._generated import KuFlowRestClient as KuFlowRestClientGenerated


class ProcessDefinitionOperations:
    """
    .. warning::
        **DO NOT** instantiate this class directly.

        Instead, you should access the following operations through
        :class:`~kuflow.rest.client.KuFlowRestClient`'s
        :attr:`process_definition` attribute.
    """

    def __init__(self, kuflow_client: KuFlowRestClientGenerated):
        self._kuflow_client = kuflow_client

    def find_process_definitions(
        self,
        size: int = 25,
        page: int = 0,
        sort: Optional[Union[str, list[str]]] = None,
        tenant_id: Optional[Union[str, list[str]]] = None,
        process_definition_code: Optional[Union[str, list[str]]] = None,
        state: Optional[
            Union[str, _models.ProcessDefinitionState, list[Union[str, _models.ProcessDefinitionState]]]
        ] = None,
        name: Optional[str] = None,
        **kwargs: Any,
    ) -> _models.ProcessDefinitionPage:
        """Find the Process Definitions that the credentials administer.

        List the live Process Definitions that the credentials used can update, each one at its latest version:
        the draft when there is one, otherwise the current one. Archived ones are not listed, nor the ones with a
        task whose form is made of elements, a deprecated kind of form.

        Available sort query values: name, code.

        :keyword size: The number of records returned within a single API call. Default value is 25.
        :type size: int
        :keyword page: The page number of the current page in the returned records, 0 is the first page.
                       Default value is 0.
        :type page: int
        :keyword sort: Sorting criteria in the format: property{,asc|desc}. Example: name,desc

                       Default sort order is ascending. Multiple sort criteria are supported.

                       Please refer to the method description for supported properties. Default value is None.
        :type sort: Optional[Union[str, List[str]]]
        :keyword tenant_id: Filter by tenantId. Default value is None.
        :type tenant_id: Optional[Union[str, List[str]]]
        :keyword process_definition_code: Filter by process definition codes. Default value is None.
        :type process_definition_code: Optional[Union[str, List[str]]]
        :keyword state: Filter by process definition states. Known values are: "DRAFT", "PUBLISHED" and
                        "UNPUBLISHED". Default value is None.
        :type state: Optional[Union[str, ProcessDefinitionState, List[Union[str, ProcessDefinitionState]]]]
        :keyword name: Filter by the process definitions whose name has every word of this text, in any order,
                       without regard to case or accents. Default value is None.
        :type name: Optional[str]
        :return: ProcessDefinitionPage
        :rtype: ~kuflow.rest.models.ProcessDefinitionPage
        :raises ~azure.core.exceptions.HttpResponseError:
        """
        if sort is not None and isinstance(sort, str):
            sort = [sort]

        if tenant_id is not None and isinstance(tenant_id, str):
            tenant_id = [tenant_id]

        if process_definition_code is not None and isinstance(process_definition_code, str):
            process_definition_code = [process_definition_code]

        if state is not None and isinstance(state, str):
            state = [state]

        return self._kuflow_client.process_definition.find_process_definitions(
            size=size,
            page=page,
            sort=sort,
            tenant_id=tenant_id,
            process_definition_code=process_definition_code,
            state=state,
            name=name,
            **kwargs,
        )

    def retrieve_process_definition(
        self, id: str, version: Optional[str] = None, **kwargs: Any
    ) -> _models.ProcessDefinition:
        """Get a Process Definition by ID.

        Returns the whole Process Definition when the credentials used can update it: its forms, its tasks and
        threads, its actions, schedulers and permissions, and its workflow. Without ``version``, at its latest
        version: the draft when there is one, otherwise the current one. An archived one is not found, nor one
        whose version has a task whose form is made of elements, a deprecated kind of form.

        :param id: The resource ID. Required.
        :type id: str
        :keyword version: The id of a version of the process definition. Without it, its latest version.
                          Default value is None.
        :type version: Optional[str]
        :return: ProcessDefinition
        :rtype: ~kuflow.rest.models.ProcessDefinition
        :raises ~azure.core.exceptions.HttpResponseError:
        """
        return self._kuflow_client.process_definition.retrieve_process_definition(id=id, version=version, **kwargs)

    def update_process_definition(
        self,
        id: str,
        process_definition: _models.ProcessDefinition,
        dry_run: bool = False,
        **kwargs: Any,
    ) -> _models.ProcessDefinition:
        """Update a Process Definition.

        Replaces the Process Definition with the one given, whole, as ``retrieve_process_definition`` returns
        it, when the credentials used can update it. Its ``revision`` and its ``version`` have to be the ones that
        the definition has now, at its latest version: otherwise the answer is a conflict (409), because it
        changed after it was read. One equal to the one that the definition has changes nothing and is not a
        conflict, whatever its revision.

        Strict, and all or nothing: a property that is not known, a value that is not valid or a change outside
        what can be changed yet is a bad request (400) with one error for each, whose location is the JSON Pointer
        of the change in the Process Definition given, and nothing is applied.

        What can be changed yet, all of it in the draft, which a published definition gets when it has none:

        * Its forms (``structure_data_definition_entries``) and its tasks and threads
          (``process_item_definitions``): add, remove or change them. They are matched by their ``id``, and a
          new one comes with a new UUID that the client gives.
        * Of a form, its content (its ``json_definition``, but its ``type``). Of a task, what it does (its
          ``task``).
        * The name of a form, and the name, description and notifications of a task or thread, while only the
          draft has it: in a published version they would change at once.

        Codes, types and permissions (``rbac_entries``) do not change. A new task or thread has no permissions,
        and it needs a ``description``, as every one has it. Removing what another part names (the form of a
        task, the form of the metadata or of the entity, or the task or thread that an action creates) is a bad
        request that says who names it. Nothing is published.

        With ``dry_run``, nothing is applied, and the answer is the Process Definition as it would be. When the
        changes would start a draft, the ``id`` of its version is not kept, nor is the ``revision``.

        :param id: The resource ID. Required.
        :type id: str
        :param process_definition: The whole Process Definition, as it has to be. Required.
        :type process_definition: ~kuflow.rest.models.ProcessDefinition
        :keyword dry_run: When true, nothing is applied, and the answer is what it would be. Default value is
                          False.
        :type dry_run: bool
        :return: ProcessDefinition
        :rtype: ~kuflow.rest.models.ProcessDefinition
        :raises ~azure.core.exceptions.HttpResponseError:
        """
        return self._kuflow_client.process_definition.update_process_definition(
            id=id, process_definition=process_definition, dry_run=dry_run, **kwargs
        )
