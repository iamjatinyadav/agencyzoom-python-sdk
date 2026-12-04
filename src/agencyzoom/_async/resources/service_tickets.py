"""Service center: ``client.service_tickets``."""

from __future__ import annotations

from functools import cached_property
from typing import Any, AsyncIterator, List, Mapping

from ..._utils import build_body
from ...models import (
    AmsPolicy,
    GenericSuccessResponse,
    Quote,
    SearchServiceTicketResponse,
    SearchServiceTicketsRequest,
    ServiceTicketCompleteRequest,
    ServiceTicketCreateRequest,
    ServiceTicketDetail,
    ServiceTicketQuoteRequest,
    ServiceTicketUpdateRequest,
    WrittenPolicy,
)
from .._resource import AsyncAPIResource

__all__ = ["AsyncServiceTicketQuotes", "AsyncServiceTickets"]

Body = Mapping[str, Any]


class AsyncServiceTickets(AsyncAPIResource):
    """Search, get, create, update and complete service tickets, and manage their quotes."""

    @cached_property
    def quotes(self) -> AsyncServiceTicketQuotes:
        return AsyncServiceTicketQuotes(self._http)

    async def search(
        self, body: SearchServiceTicketsRequest | Body | None = None, /, **filters: Any
    ) -> SearchServiceTicketResponse:
        """Search service tickets (one page). ``POST /serviceTicket/service-tickets/list``"""
        payload = build_body(SearchServiceTicketsRequest, body, filters)
        return await self._call(
            "service_tickets.search",
            body=payload,
            cast_to=SearchServiceTicketResponse,
        )

    def paginate(
        self, body: SearchServiceTicketsRequest | Body | None = None, /, **filters: Any
    ) -> AsyncIterator[ServiceTicketDetail]:
        """Iterate over every matching service ticket, fetching pages lazily."""
        payload = build_body(SearchServiceTicketsRequest, body, filters)
        return self._paginate(
            "service_tickets.search",
            payload,
            items_key="serviceTickets",
            item_type=ServiceTicketDetail,
            page_size=100,
        )

    async def get(self, ticket_id: int) -> ServiceTicketDetail:
        """``GET /serviceTicket/service-tickets/{id}``"""
        return await self._call(
            "service_tickets.get",
            path_params={"ticket_id": ticket_id},
            cast_to=ServiceTicketDetail,
        )

    async def create(
        self, body: ServiceTicketCreateRequest | Body | None = None, /, **fields: Any
    ) -> GenericSuccessResponse:
        """``POST /serviceTicket/service-tickets/create``"""
        payload = build_body(ServiceTicketCreateRequest, body, fields)
        return await self._call(
            "service_tickets.create",
            body=payload,
            cast_to=GenericSuccessResponse,
        )

    async def update(
        self,
        ticket_id: int,
        body: ServiceTicketUpdateRequest | Body | None = None,
        /,
        **fields: Any,
    ) -> GenericSuccessResponse:
        """``PUT /serviceTicket/service-tickets/{id}``"""
        payload = build_body(ServiceTicketUpdateRequest, body, fields)
        return await self._call(
            "service_tickets.update",
            path_params={"ticket_id": ticket_id},
            body=payload,
            cast_to=GenericSuccessResponse,
        )

    async def complete(
        self,
        ticket_id: int,
        *,
        resolution_id: int,
        resolution_desc: str | None = None,
        cancel_related_tasks: bool | None = None,
    ) -> GenericSuccessResponse:
        """``POST /serviceTicket/service-tickets/{id}/complete``"""
        fields: dict[str, Any] = {"id": ticket_id, "resolution_id": resolution_id}
        if resolution_desc is not None:
            fields["resolution_desc"] = resolution_desc
        if cancel_related_tasks is not None:
            fields["cancel_related_tasks"] = cancel_related_tasks
        payload = build_body(ServiceTicketCompleteRequest, None, fields)
        return await self._call(
            "service_tickets.complete",
            path_params={"ticket_id": ticket_id},
            body=payload,
            cast_to=GenericSuccessResponse,
        )

    async def list_policies(self, ticket_id: int) -> list[WrittenPolicy]:
        """``GET /serviceTicket/service-tickets/{id}/policies``"""
        return await self._call(
            "service_tickets.list_policies",
            path_params={"ticket_id": ticket_id},
            cast_to=List[WrittenPolicy],
        )

    async def list_ams_policies(self, ticket_id: int) -> list[AmsPolicy]:
        """``GET /serviceTicket/service-tickets/{id}/ams-policies``"""
        return await self._call(
            "service_tickets.list_ams_policies",
            path_params={"ticket_id": ticket_id},
            cast_to=List[AmsPolicy],
        )


class AsyncServiceTicketQuotes(AsyncAPIResource):
    """``client.service_tickets.quotes``"""

    async def list(self, ticket_id: int) -> list[Quote]:
        """``GET /serviceTicket/service-tickets/{id}/quotes``"""
        return await self._call(
            "service_tickets.quotes.list",
            path_params={"ticket_id": ticket_id},
            cast_to=List[Quote],
        )

    async def create(
        self,
        ticket_id: int,
        body: ServiceTicketQuoteRequest | Body | None = None,
        /,
        **fields: Any,
    ) -> GenericSuccessResponse:
        """Add a quote (``carrier_id``, ``product_line_id``, ``items``, ``premium``).
        ``POST /serviceTicket/service-tickets/{id}/quote``"""
        payload = build_body(ServiceTicketQuoteRequest, body, fields)
        return await self._call(
            "service_tickets.quotes.create",
            path_params={"ticket_id": ticket_id},
            body=payload,
            cast_to=GenericSuccessResponse,
        )

    async def update(
        self,
        ticket_id: int,
        quote_id: int,
        body: ServiceTicketQuoteRequest | Body | None = None,
        /,
        **fields: Any,
    ) -> GenericSuccessResponse:
        """``PUT /serviceTicket/service-tickets/{id}/quote/{quoteId}``"""
        payload = build_body(ServiceTicketQuoteRequest, body, fields)
        return await self._call(
            "service_tickets.quotes.update",
            path_params={"ticket_id": ticket_id, "quote_id": quote_id},
            body=payload,
            cast_to=GenericSuccessResponse,
        )

    async def delete(self, ticket_id: int, quote_id: int) -> GenericSuccessResponse:
        """``DELETE /serviceTicket/service-tickets/{id}/quote/{quoteId}``"""
        return await self._call(
            "service_tickets.quotes.delete",
            path_params={"ticket_id": ticket_id, "quote_id": quote_id},
            cast_to=GenericSuccessResponse,
        )
