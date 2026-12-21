# Messages

Types:

```python
from sendblue_api.types import (
    MessageContent,
    MessageResponse,
    MessageRetrieveResponse,
    MessageListResponse,
)
```

Methods:

- <code title="get /api/v2/messages/{message_id}">client.messages.<a href="./src/sendblue_api/resources/messages/messages.py">retrieve</a>(message_id) -> <a href="./src/sendblue_api/types/message_retrieve_response.py">MessageRetrieveResponse</a></code>
- <code title="get /api/v2/messages">client.messages.<a href="./src/sendblue_api/resources/messages/messages.py">list</a>(\*\*<a href="src/sendblue_api/types/message_list_params.py">params</a>) -> <a href="./src/sendblue_api/types/message_list_response.py">MessageListResponse</a></code>
- <code title="get /api/status">client.messages.<a href="./src/sendblue_api/resources/messages/messages.py">get_status</a>(\*\*<a href="src/sendblue_api/types/message_get_status_params.py">params</a>) -> <a href="./src/sendblue_api/types/message_response.py">MessageResponse</a></code>
- <code title="post /api/send-message">client.messages.<a href="./src/sendblue_api/resources/messages/messages.py">send</a>(\*\*<a href="src/sendblue_api/types/message_send_params.py">params</a>) -> <a href="./src/sendblue_api/types/message_response.py">MessageResponse</a></code>
- <code title="post /api/messages/{message_handle}/update-app-card">client.messages.<a href="./src/sendblue_api/resources/messages/messages.py">update_app_card</a>(message_handle, \*\*<a href="src/sendblue_api/types/message_update_app_card_params.py">params</a>) -> <a href="./src/sendblue_api/types/message_response.py">MessageResponse</a></code>

## V2

### Verify

#### Services

##### Verifications

Types:

```python
from sendblue_api.types.messages.v2.verify.services import (
    VerificationCreateResponse,
    VerificationRetrieveResponse,
)
```

Methods:

- <code title="post /api/v2/verify/services/{service_sid}/verifications">client.messages.v2.verify.services.verifications.<a href="./src/sendblue_api/resources/messages/v2/verify/services/verifications.py">create</a>(service_sid, \*\*<a href="src/sendblue_api/types/messages/v2/verify/services/verification_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/messages/v2/verify/services/verification_create_response.py">VerificationCreateResponse</a></code>
- <code title="get /api/v2/verify/services/{service_sid}/verifications/{verification_sid}">client.messages.v2.verify.services.verifications.<a href="./src/sendblue_api/resources/messages/v2/verify/services/verifications.py">retrieve</a>(verification_sid, \*, service_sid) -> <a href="./src/sendblue_api/types/messages/v2/verify/services/verification_retrieve_response.py">VerificationRetrieveResponse</a></code>

# Groups

Types:

```python
from sendblue_api.types import GroupPhoto, GroupModifyResponse
```

Methods:

- <code title="post /api/modify-group">client.groups.<a href="./src/sendblue_api/resources/groups.py">modify</a>(\*\*<a href="src/sendblue_api/types/group_modify_params.py">params</a>) -> <a href="./src/sendblue_api/types/group_modify_response.py">GroupModifyResponse</a></code>
- <code title="post /api/send-group-message">client.groups.<a href="./src/sendblue_api/resources/groups.py">send_message</a>(\*\*<a href="src/sendblue_api/types/group_send_message_params.py">params</a>) -> <a href="./src/sendblue_api/types/message_response.py">MessageResponse</a></code>

# MediaObjects

Types:

```python
from sendblue_api.types import MediaObjectUploadResponse
```

Methods:

- <code title="post /api/upload-media-object">client.media_objects.<a href="./src/sendblue_api/resources/media_objects.py">upload</a>(\*\*<a href="src/sendblue_api/types/media_object_upload_params.py">params</a>) -> <a href="./src/sendblue_api/types/media_object_upload_response.py">MediaObjectUploadResponse</a></code>

# Lookups

Types:

```python
from sendblue_api.types import (
    LookupCheckCapabilitiesResponse,
    LookupCheckRcsAvailabilityResponse,
    LookupLookupNumberResponse,
)
```

Methods:

- <code title="get /api/check-capabilities">client.lookups.<a href="./src/sendblue_api/resources/lookups.py">check_capabilities</a>(\*\*<a href="src/sendblue_api/types/lookup_check_capabilities_params.py">params</a>) -> <a href="./src/sendblue_api/types/lookup_check_capabilities_response.py">LookupCheckCapabilitiesResponse</a></code>
- <code title="get /api/check-rcs-availability">client.lookups.<a href="./src/sendblue_api/resources/lookups.py">check_rcs_availability</a>(\*\*<a href="src/sendblue_api/types/lookup_check_rcs_availability_params.py">params</a>) -> <a href="./src/sendblue_api/types/lookup_check_rcs_availability_response.py">LookupCheckRcsAvailabilityResponse</a></code>
- <code title="get /api/evaluate-service">client.lookups.<a href="./src/sendblue_api/resources/lookups.py">lookup_number</a>(\*\*<a href="src/sendblue_api/types/lookup_lookup_number_params.py">params</a>) -> <a href="./src/sendblue_api/types/lookup_lookup_number_response.py">LookupLookupNumberResponse</a></code>

# TypingIndicators

Types:

```python
from sendblue_api.types import TypingIndicatorSendResponse
```

Methods:

- <code title="post /api/send-typing-indicator">client.typing_indicators.<a href="./src/sendblue_api/resources/typing_indicators.py">send</a>(\*\*<a href="src/sendblue_api/types/typing_indicator_send_params.py">params</a>) -> <a href="./src/sendblue_api/types/typing_indicator_send_response.py">TypingIndicatorSendResponse</a></code>

# Contacts

Types:

```python
from sendblue_api.types import (
    Contact,
    ContactCreateResponse,
    ContactRetrieveResponse,
    ContactUpdateResponse,
    ContactListResponse,
    ContactDeleteResponse,
    ContactCountResponse,
    ContactLookupResponse,
    ContactOptOutResponse,
    ContactVerifyResponse,
)
```

Methods:

- <code title="post /api/v2/contacts">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">create</a>(\*\*<a href="src/sendblue_api/types/contact_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/contact_create_response.py">ContactCreateResponse</a></code>
- <code title="get /api/v2/contacts/{phone_number}">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">retrieve</a>(phone_number) -> <a href="./src/sendblue_api/types/contact_retrieve_response.py">ContactRetrieveResponse</a></code>
- <code title="put /api/v2/contacts/{phone_number}">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">update</a>(phone_number, \*\*<a href="src/sendblue_api/types/contact_update_params.py">params</a>) -> <a href="./src/sendblue_api/types/contact_update_response.py">ContactUpdateResponse</a></code>
- <code title="get /api/v2/contacts">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">list</a>(\*\*<a href="src/sendblue_api/types/contact_list_params.py">params</a>) -> <a href="./src/sendblue_api/types/contact_list_response.py">ContactListResponse</a></code>
- <code title="delete /api/v2/contacts/{phone_number}">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">delete</a>(phone_number) -> <a href="./src/sendblue_api/types/contact_delete_response.py">ContactDeleteResponse</a></code>
- <code title="get /api/v2/contacts/count">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">count</a>() -> <a href="./src/sendblue_api/types/contact_count_response.py">ContactCountResponse</a></code>
- <code title="post /api/v2/contacts/lookup">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">lookup</a>(\*\*<a href="src/sendblue_api/types/contact_lookup_params.py">params</a>) -> <a href="./src/sendblue_api/types/contact_lookup_response.py">ContactLookupResponse</a></code>
- <code title="post /api/v2/contacts/opt-out">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">opt_out</a>(\*\*<a href="src/sendblue_api/types/contact_opt_out_params.py">params</a>) -> <a href="./src/sendblue_api/types/contact_opt_out_response.py">ContactOptOutResponse</a></code>
- <code title="post /api/v2/contacts/verify">client.contacts.<a href="./src/sendblue_api/resources/contacts/contacts.py">verify</a>(\*\*<a href="src/sendblue_api/types/contact_verify_params.py">params</a>) -> <a href="./src/sendblue_api/types/contact_verify_response.py">ContactVerifyResponse</a></code>

## Bulk

Types:

```python
from sendblue_api.types.contacts import BulkCreateResponse, BulkDeleteResponse
```

Methods:

- <code title="post /api/v2/contacts/bulk">client.contacts.bulk.<a href="./src/sendblue_api/resources/contacts/bulk.py">create</a>(\*\*<a href="src/sendblue_api/types/contacts/bulk_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/contacts/bulk_create_response.py">BulkCreateResponse</a></code>
- <code title="delete /api/v2/contacts">client.contacts.bulk.<a href="./src/sendblue_api/resources/contacts/bulk.py">delete</a>(\*\*<a href="src/sendblue_api/types/contacts/bulk_delete_params.py">params</a>) -> <a href="./src/sendblue_api/types/contacts/bulk_delete_response.py">BulkDeleteResponse</a></code>

# Webhooks

Types:

```python
from sendblue_api.types import (
    WebhookConfiguration,
    WebhookCreateResponse,
    WebhookUpdateResponse,
    WebhookListResponse,
    WebhookDeleteResponse,
)
```

Methods:

- <code title="post /api/account/webhooks">client.webhooks.<a href="./src/sendblue_api/resources/webhooks.py">create</a>(\*\*<a href="src/sendblue_api/types/webhook_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/webhook_create_response.py">WebhookCreateResponse</a></code>
- <code title="put /api/account/webhooks">client.webhooks.<a href="./src/sendblue_api/resources/webhooks.py">update</a>(\*\*<a href="src/sendblue_api/types/webhook_update_params.py">params</a>) -> <a href="./src/sendblue_api/types/webhook_update_response.py">WebhookUpdateResponse</a></code>
- <code title="get /api/account/webhooks">client.webhooks.<a href="./src/sendblue_api/resources/webhooks.py">list</a>() -> <a href="./src/sendblue_api/types/webhook_list_response.py">WebhookListResponse</a></code>
- <code title="delete /api/account/webhooks">client.webhooks.<a href="./src/sendblue_api/resources/webhooks.py">delete</a>(\*\*<a href="src/sendblue_api/types/webhook_delete_params.py">params</a>) -> <a href="./src/sendblue_api/types/webhook_delete_response.py">WebhookDeleteResponse</a></code>

# SendCarousel

Types:

```python
from sendblue_api.types import SendCarouselSendResponse
```

Methods:

- <code title="post /api/send-carousel">client.send_carousel.<a href="./src/sendblue_api/resources/send_carousel.py">send</a>(\*\*<a href="src/sendblue_api/types/send_carousel_send_params.py">params</a>) -> <a href="./src/sendblue_api/types/send_carousel_send_response.py">SendCarouselSendResponse</a></code>

# V2

## Totp

Types:

```python
from sendblue_api.types.v2 import TotpGetCodeResponse
```

Methods:

- <code title="get /api/v2/totp/code/{secret_id}">client.v2.totp.<a href="./src/sendblue_api/resources/v2/totp/totp.py">get_code</a>(secret_id) -> <a href="./src/sendblue_api/types/v2/totp_get_code_response.py">TotpGetCodeResponse</a></code>

### Secrets

Types:

```python
from sendblue_api.types.v2.totp import (
    SecretCreateResponse,
    SecretListResponse,
    SecretDeleteResponse,
)
```

Methods:

- <code title="post /api/v2/totp/secrets">client.v2.totp.secrets.<a href="./src/sendblue_api/resources/v2/totp/secrets.py">create</a>(\*\*<a href="src/sendblue_api/types/v2/totp/secret_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/v2/totp/secret_create_response.py">SecretCreateResponse</a></code>
- <code title="get /api/v2/totp/secrets">client.v2.totp.secrets.<a href="./src/sendblue_api/resources/v2/totp/secrets.py">list</a>() -> <a href="./src/sendblue_api/types/v2/totp/secret_list_response.py">SecretListResponse</a></code>
- <code title="delete /api/v2/totp/secrets/{secret_id}">client.v2.totp.secrets.<a href="./src/sendblue_api/resources/v2/totp/secrets.py">delete</a>(secret_id) -> <a href="./src/sendblue_api/types/v2/totp/secret_delete_response.py">SecretDeleteResponse</a></code>

## Seats

Types:

```python
from sendblue_api.types.v2 import (
    SeatCreateResponse,
    SeatRetrieveResponse,
    SeatUpdateResponse,
    SeatListResponse,
    SeatCountResponse,
)
```

Methods:

- <code title="post /api/v2/seats">client.v2.seats.<a href="./src/sendblue_api/resources/v2/seats.py">create</a>(\*\*<a href="src/sendblue_api/types/v2/seat_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/v2/seat_create_response.py">SeatCreateResponse</a></code>
- <code title="get /api/v2/seats/{seat_id}">client.v2.seats.<a href="./src/sendblue_api/resources/v2/seats.py">retrieve</a>(seat_id) -> <a href="./src/sendblue_api/types/v2/seat_retrieve_response.py">SeatRetrieveResponse</a></code>
- <code title="patch /api/v2/seats/{seat_id}">client.v2.seats.<a href="./src/sendblue_api/resources/v2/seats.py">update</a>(seat_id, \*\*<a href="src/sendblue_api/types/v2/seat_update_params.py">params</a>) -> <a href="./src/sendblue_api/types/v2/seat_update_response.py">SeatUpdateResponse</a></code>
- <code title="get /api/v2/seats">client.v2.seats.<a href="./src/sendblue_api/resources/v2/seats.py">list</a>(\*\*<a href="src/sendblue_api/types/v2/seat_list_params.py">params</a>) -> <a href="./src/sendblue_api/types/v2/seat_list_response.py">SeatListResponse</a></code>
- <code title="get /api/v2/seats/count">client.v2.seats.<a href="./src/sendblue_api/resources/v2/seats.py">count</a>(\*\*<a href="src/sendblue_api/types/v2/seat_count_params.py">params</a>) -> <a href="./src/sendblue_api/types/v2/seat_count_response.py">SeatCountResponse</a></code>

## Groups

Types:

```python
from sendblue_api.types.v2 import GroupRetrieveResponse, GroupRenameResponse, GroupSetPhotoResponse
```

Methods:

- <code title="get /api/v2/groups/{group_id}">client.v2.groups.<a href="./src/sendblue_api/resources/v2/groups.py">retrieve</a>(group_id) -> <a href="./src/sendblue_api/types/v2/group_retrieve_response.py">GroupRetrieveResponse</a></code>
- <code title="post /api/v2/groups/{group_id}/name">client.v2.groups.<a href="./src/sendblue_api/resources/v2/groups.py">rename</a>(group_id, \*\*<a href="src/sendblue_api/types/v2/group_rename_params.py">params</a>) -> <a href="./src/sendblue_api/types/v2/group_rename_response.py">GroupRenameResponse</a></code>
- <code title="post /api/v2/groups/{group_id}/photo">client.v2.groups.<a href="./src/sendblue_api/resources/v2/groups.py">set_photo</a>(group_id, \*\*<a href="src/sendblue_api/types/v2/group_set_photo_params.py">params</a>) -> <a href="./src/sendblue_api/types/v2/group_set_photo_response.py">GroupSetPhotoResponse</a></code>

# Lines

Types:

```python
from sendblue_api.types import (
    LineContactStatusResponse,
    LineUsageDailyWindow,
    LineUsageResponse,
    LineUsageSnapshot,
    LineUsageWindow,
    LineContactStatusResponse,
    LineUsageResponse,
    LineUsageSnapshot,
    LineUsageWindow,
    LineUsageDailyWindow,
    LineState,
    LineGetStateResponse,
)
```

Methods:

- <code title="get /api/v2/lines/contact-status">client.lines.<a href="./src/sendblue_api/resources/lines/lines.py">get_contact_status</a>(\*\*<a href="src/sendblue_api/types/line_get_contact_status_params.py">params</a>) -> <a href="./src/sendblue_api/types/line_contact_status_response.py">LineContactStatusResponse</a></code>
- <code title="get /api/v2/lines/usage">client.lines.<a href="./src/sendblue_api/resources/lines/lines.py">get_usage</a>() -> <a href="./src/sendblue_api/types/line_usage_response.py">LineUsageResponse</a></code>
- <code title="get /api/v2/lines/state">client.lines.<a href="./src/sendblue_api/resources/lines/lines.py">get_state</a>() -> <a href="./src/sendblue_api/types/line_get_state_response.py">LineGetStateResponse</a></code>

## CallForwarding

Types:

```python
from sendblue_api.types.lines import (
    CallForwardingRetrieveResponse,
    CallForwardingUpdateResponse,
    CallForwardingDeleteResponse,
)
```

Methods:

- <code title="get /api/lines/{sendblue_number}/call-forwarding">client.lines.call_forwarding.<a href="./src/sendblue_api/resources/lines/call_forwarding.py">retrieve</a>(sendblue_number) -> <a href="./src/sendblue_api/types/lines/call_forwarding_retrieve_response.py">CallForwardingRetrieveResponse</a></code>
- <code title="put /api/lines/{sendblue_number}/call-forwarding">client.lines.call_forwarding.<a href="./src/sendblue_api/resources/lines/call_forwarding.py">update</a>(sendblue_number, \*\*<a href="src/sendblue_api/types/lines/call_forwarding_update_params.py">params</a>) -> <a href="./src/sendblue_api/types/lines/call_forwarding_update_response.py">CallForwardingUpdateResponse</a></code>
- <code title="delete /api/lines/{sendblue_number}/call-forwarding">client.lines.call_forwarding.<a href="./src/sendblue_api/resources/lines/call_forwarding.py">delete</a>(sendblue_number) -> <a href="./src/sendblue_api/types/lines/call_forwarding_delete_response.py">CallForwardingDeleteResponse</a></code>

# RequestLocation

Types:

```python
from sendblue_api.types import RequestLocationCreateResponse
```

Methods:

- <code title="post /api/request-location">client.request_location.<a href="./src/sendblue_api/resources/request_location.py">create</a>(\*\*<a href="src/sendblue_api/types/request_location_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/request_location_create_response.py">RequestLocationCreateResponse</a></code>

# Location

Types:

```python
from sendblue_api.types import LocationRetrieveResponse, LocationListResponse, LocationWatchResponse
```

Methods:

- <code title="get /api/location/{number}">client.location.<a href="./src/sendblue_api/resources/location.py">retrieve</a>(number, \*\*<a href="src/sendblue_api/types/location_retrieve_params.py">params</a>) -> <a href="./src/sendblue_api/types/location_retrieve_response.py">LocationRetrieveResponse</a></code>
- <code title="get /api/location">client.location.<a href="./src/sendblue_api/resources/location.py">list</a>(\*\*<a href="src/sendblue_api/types/location_list_params.py">params</a>) -> <a href="./src/sendblue_api/types/location_list_response.py">LocationListResponse</a></code>
- <code title="get /api/location/{number}/watch">client.location.<a href="./src/sendblue_api/resources/location.py">watch</a>(number, \*\*<a href="src/sendblue_api/types/location_watch_params.py">params</a>) -> <a href="./src/sendblue_api/types/location_watch_response.py">LocationWatchResponse</a></code>

# VerifiedContacts

Types:

```python
from sendblue_api.types import (
    VerifiedContactCreateResponse,
    VerifiedContactRetrieveResponse,
    VerifiedContactListResponse,
)
```

Methods:

- <code title="post /v3/verified-contacts">client.verified_contacts.<a href="./src/sendblue_api/resources/verified_contacts.py">create</a>(\*\*<a href="src/sendblue_api/types/verified_contact_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/verified_contact_create_response.py">VerifiedContactCreateResponse</a></code>
- <code title="get /v3/verified-contacts/{phone_number}">client.verified_contacts.<a href="./src/sendblue_api/resources/verified_contacts.py">retrieve</a>(phone_number) -> <a href="./src/sendblue_api/types/verified_contact_retrieve_response.py">VerifiedContactRetrieveResponse</a></code>
- <code title="get /v3/verified-contacts">client.verified_contacts.<a href="./src/sendblue_api/resources/verified_contacts.py">list</a>() -> <a href="./src/sendblue_api/types/verified_contact_list_response.py">VerifiedContactListResponse</a></code>

# Auth

## Tokens

Types:

```python
from sendblue_api.types.auth import TokenCreateResponse
```

Methods:

- <code title="post /v3/auth/tokens">client.auth.tokens.<a href="./src/sendblue_api/resources/auth/tokens.py">create</a>(\*\*<a href="src/sendblue_api/types/auth/token_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/auth/token_create_response.py">TokenCreateResponse</a></code>
- <code title="delete /v3/auth/tokens/{token_id}">client.auth.tokens.<a href="./src/sendblue_api/resources/auth/tokens.py">revoke</a>(token_id) -> None</code>

# Events

Types:

```python
from sendblue_api.types import AccountEvent
```

Methods:

- <code title="get /api/v2/events">client.events.<a href="./src/sendblue_api/resources/events.py">stream</a>(\*\*<a href="src/sendblue_api/types/event_stream_params.py">params</a>) -> <a href="./src/sendblue_api/types/account_event.py">AccountEvent</a></code>

# Verify

## Verifications

Types:

```python
from sendblue_api.types.verify import (
    VerificationState,
    DeliveryTarget,
    HostedVerification,
    VerificationCreateResponse,
    VerificationRetrieveResponse,
    VerificationListResponse,
)
```

Methods:

- <code title="post /api/v2/verify/services/{service_sid}/verifications">client.verify.verifications.<a href="./src/sendblue_api/resources/verify/verifications.py">create</a>(service_sid, \*\*<a href="src/sendblue_api/types/verify/verification_create_params.py">params</a>) -> <a href="./src/sendblue_api/types/verify/verification_create_response.py">VerificationCreateResponse</a></code>
- <code title="get /api/v2/verify/services/{service_sid}/verifications/{verification_sid}">client.verify.verifications.<a href="./src/sendblue_api/resources/verify/verifications.py">retrieve</a>(verification_sid, \*, service_sid) -> <a href="./src/sendblue_api/types/verify/verification_retrieve_response.py">VerificationRetrieveResponse</a></code>
- <code title="get /api/v2/verify/verifications">client.verify.verifications.<a href="./src/sendblue_api/resources/verify/verifications.py">list</a>(\*\*<a href="src/sendblue_api/types/verify/verification_list_params.py">params</a>) -> <a href="./src/sendblue_api/types/verify/verification_list_response.py">VerificationListResponse</a></code>
