# Copyright (c) 2012-2013 Benjamin Bruheim <grolgh@gmail.com>
# This file is covered by the LGPLv3 or later, read COPYING for details.
from django.urls import URLPattern, URLResolver, include, path, re_path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from rest_framework import parsers
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.routers import SimpleRouter

import agenda.tvanytime.views as tvanytime_views
import airlog.views as airlog_views
import api.auth.views as auth_views
import api.csp_report as csp_report_views
import api.grant_request.views as grant_request_views
import api.grants.views as grant_views
import api.graphics.views as graphic_views
import api.live.views as live_views
import api.mediamtx as mediamtx_views
import api.organization.affidavit as organization_affidavit
import api.organization.invitations as organization_invitations
import api.organization.members as organization_members
import api.organization.views as organization_views
import api.playout.views as playout_views
import api.posters.views as poster_views
import api.program_image.views as program_image_views
import api.recurring_slot.views as recurring_slot_views
import api.schedule.views as schedule_views
import api.series.views as series_views
import api.video.views as video_views
import api.videofile.views as videofile_views
import recordings.views as recording_views
from api.auth import password_reset, two_factor, webauthn
from fkweb.views import CsrfView

from . import views

# Registered under the "api/" prefix that path("api/", include(...)) supplies
# at the bottom of this file, so none of these repeat it.
router = SimpleRouter(trailing_slash=False)
router.register(r"asrun", views.AsRunViewSet, "asrun")
router.register(r"categories", views.CategoryViewSet)
router.register(r"scheduleitems", schedule_views.ScheduleitemViewSet, "api-scheduleitem")
router.register(r"grants", grant_views.AirtimeGrantViewSet, "api-grant")
router.register(r"posters", poster_views.PosterViewSet, "api-poster")
router.register(r"graphics", graphic_views.GraphicViewSet, "api-graphic")
router.register(r"videofiles", videofile_views.VideoFileViewSet, "api-videofile")


class ObtainAuthTokenJsonOnly(ObtainAuthToken):
    """If we don't restrict this to JSON-only, the Python generated
    code tries to both send form-multipart and JSON."""

    parser_classes = (parsers.JSONParser,)
    # Asks accounts with two-factor on for `otp` too (fk-cli logs in here).
    serializer_class = two_factor.AuthTokenWithSecondFactorSerializer


# Annotated because the opening literal is all patterns, which would fix
# the inferred type as list[URLPattern]; the router and include() both
# contribute resolvers further down.
api_patterns: list[URLPattern | URLResolver] = [
    path("mediamtx/auth", mediamtx_views.authenticate, name="api-mediamtx-auth"),
    path("mediamtx/pull/<uuid:stream_id>", mediamtx_views.pull_url, name="api-mediamtx-pull"),
    path("playout/events", playout_views.events, name="api-playout-events"),
    path("csrf", CsrfView.as_view(), name="api-csrf-detail"),
    path("csp-report", csp_report_views.report, name="api-csp-report"),
    # Auth
    path("user/register", auth_views.UserCreate.as_view(), name="api-user-create"),
    path("user/login", auth_views.UserLogin.as_view(), name="api-user-login"),
    path("user/logout", auth_views.UserLogout.as_view(), name="api-user-logout"),
    path("user/2fa", two_factor.TwoFactorStatus.as_view(), name="api-user-2fa"),
    path("user/2fa/verify", two_factor.TwoFactorVerify.as_view(), name="api-user-2fa-verify"),
    path("user/2fa/totp/setup", two_factor.TotpSetup.as_view(), name="api-user-2fa-totp-setup"),
    path(
        "user/2fa/totp/confirm", two_factor.TotpConfirm.as_view(), name="api-user-2fa-totp-confirm"
    ),
    path(
        "user/2fa/webauthn/register/begin",
        webauthn.RegisterBegin.as_view(),
        name="api-user-2fa-webauthn-register-begin",
    ),
    path(
        "user/2fa/webauthn/register/complete",
        webauthn.RegisterComplete.as_view(),
        name="api-user-2fa-webauthn-register-complete",
    ),
    path(
        "user/2fa/webauthn/begin",
        webauthn.SecondFactorBegin.as_view(),
        name="api-user-2fa-webauthn-begin",
    ),
    path(
        "user/2fa/webauthn/complete",
        webauthn.SecondFactorComplete.as_view(),
        name="api-user-2fa-webauthn-complete",
    ),
    path(
        "user/2fa/methods/<str:method>",
        two_factor.TwoFactorMethod.as_view(),
        name="api-user-2fa-method",
    ),
    path(
        "user/2fa/recovery-codes",
        two_factor.TwoFactorRecoveryCodes.as_view(),
        name="api-user-2fa-recovery-codes",
    ),
    path(
        "user/login/passkey",
        webauthn.PasskeysAvailable.as_view(),
        name="api-user-login-passkey",
    ),
    path(
        "user/login/passkey/begin",
        webauthn.PasskeyLoginBegin.as_view(),
        name="api-user-login-passkey-begin",
    ),
    path(
        "user/login/passkey/complete",
        webauthn.PasskeyLoginComplete.as_view(),
        name="api-user-login-passkey-complete",
    ),
    path(
        "user/password",
        password_reset.PasswordChange.as_view(),
        name="api-user-password-change",
    ),
    path(
        "user/password-reset",
        password_reset.PasswordResetRequest.as_view(),
        name="api-user-password-reset",
    ),
    path(
        "user/password-reset/confirm",
        password_reset.PasswordResetConfirm.as_view(),
        name="api-user-password-reset-confirm",
    ),
    path("user", auth_views.UserDetail.as_view(), name="api-user-detail"),
    path("obtain-token", ObtainAuthTokenJsonOnly.as_view(), name="api-token-auth"),
    # Video
    path("videos", video_views.VideoList.as_view(), name="api-video-list"),
    path(
        "videos/<int:video_id>/images",
        program_image_views.ProgramImageViewSet.as_view({"get": "list", "post": "create"}),
        name="api-program-image-list",
    ),
    path(
        "videos/<int:video_id>/images/<int:pk>",
        program_image_views.ProgramImageViewSet.as_view(
            {
                "get": "retrieve",
                "put": "update",
                "patch": "partial_update",
                "delete": "destroy",
            }
        ),
        name="api-program-image-detail",
    ),
    path(
        "videos/<int:pk>/upload",
        video_views.VideoUpload.as_view(),
        name="api-video-upload",
    ),
    path(
        "videos/<int:pk>/upload_token",
        video_views.VideoUploadTokenDetail.as_view(),
        name="api-video-upload-token-detail",
    ),
    path(
        "videos/<int:pk>/upload_token/verify",
        video_views.VideoUploadTokenVerification.as_view(),
        name="api-video-upload-token-verification",
    ),
    path(
        "videos/<int:pk>/ingest",
        video_views.VideoIngestJobDetail.as_view(),
        name="api-video-ingest-job-detail",
    ),
    path(
        "videos/<int:pk>/media_metadata",
        video_views.VideoMediaMetadataDetail.as_view(),
        name="api-video-media-metadata",
    ),
    path("videos/<int:pk>", video_views.VideoDetail.as_view(), name="api-video-detail"),
    # Ingest. Not under videos/ like the reporting endpoint above: a claim
    # asks for whichever video needs work next, so there is no id to hang
    # it off.
    path("ingest/claim", video_views.IngestClaim.as_view(), name="api-ingest-claim"),
    # The air log (staff only): what aired, a week back.
    path("airlog/coverage", airlog_views.AirlogCoverage.as_view(), name="api-airlog-coverage"),
    path("airlog/playlist.m3u8", airlog_views.AirlogPlaylist.as_view(), name="api-airlog-playlist"),
    path(
        "airlog/segments/<path:path>",
        airlog_views.AirlogSegment.as_view(),
        name="api-airlog-segment",
    ),
    path(
        "recordings/<int:pk>",
        recording_views.RecordingDetail.as_view(),
        name="api-recording-detail",
    ),
    path(
        "recordings/<int:pk>/result",
        recording_views.RecordingResult.as_view(),
        name="api-recording-result",
    ),
    # Series
    path("series", series_views.SeriesList.as_view(), name="api-series-list"),
    path("series/<int:pk>", series_views.SeriesDetail.as_view(), name="api-series-detail"),
    # Organization
    path(
        "organization",
        organization_views.OrganizationList.as_view(),
        name="api-organization-list",
    ),
    path(
        "organization/<int:pk>",
        organization_views.OrganizationDetail.as_view(),
        name="api-organization-detail",
    ),
    # The signed editor affidavit, uploaded as a scan for staff to verify.
    path(
        "organization/<int:pk>/affidavit",
        organization_affidavit.OrganizationAffidavit.as_view(),
        name="api-organization-affidavit",
    ),
    path(
        "organization/<int:pk>/affidavit/<int:submission_id>/file",
        organization_affidavit.AffidavitFile.as_view(),
        name="api-organization-affidavit-file",
    ),
    # Who works for the organization; the editor manages its members.
    path(
        "organization/<int:pk>/members",
        organization_members.OrganizationMembers.as_view(),
        name="api-organization-members",
    ),
    path(
        "organization/<int:pk>/members/<int:user_id>",
        organization_members.OrganizationMember.as_view(),
        name="api-organization-member",
    ),
    # Invitations to join: the editor invites an address, the e-mailed link
    # accepts (or creates an account and accepts).
    path(
        "organization/<int:pk>/invitations",
        organization_invitations.OrganizationInvitations.as_view(),
        name="api-organization-invitations",
    ),
    path(
        "organization/<int:pk>/invitations/<int:invitation_id>",
        organization_invitations.OrganizationInvitationDetail.as_view(),
        name="api-organization-invitation",
    ),
    path(
        "invitations/<str:token>",
        organization_invitations.InvitationByToken.as_view(),
        name="api-invitation",
    ),
    path(
        "invitations/<str:token>/accept",
        organization_invitations.AcceptInvitation.as_view(),
        name="api-invitation-accept",
    ),
    # Prefills the form for a new organization from Brønnøysundregistrene.
    path(
        "organization/brreg/<str:orgnr>",
        organization_views.BrregLookup.as_view(),
        name="api-organization-brreg-lookup",
    ),
    # Live contribution: an organization sets up and checks its own feed.
    path(
        "organization/<int:pk>/live-sources",
        live_views.OrganizationLiveSourceList.as_view(),
        name="api-organization-live-source-list",
    ),
    path(
        "live-sources/<int:pk>",
        live_views.LiveSourceDetail.as_view(),
        name="api-live-source-detail",
    ),
    path(
        "live-sources/<int:pk>/encoder-keys",
        live_views.LiveSourceEncoderKeys.as_view(),
        name="api-live-source-encoder-keys",
    ),
    path(
        "live-sources/<int:pk>/encoder-keys/<int:key_pk>/replace",
        live_views.EncoderKeyReplace.as_view(),
        name="api-live-source-encoder-key-replace",
    ),
    path(
        "live-sources/<int:pk>/encoder-keys/<int:key_pk>",
        live_views.EncoderKeyRevoke.as_view(),
        name="api-live-source-encoder-key-revoke",
    ),
    path(
        "live-sources/<int:pk>/signal/history",
        live_views.LiveSourceSignalHistory.as_view(),
        name="api-live-source-signal-history",
    ),
    path(
        "live-sources/<int:pk>/signal",
        live_views.LiveSourceSignal.as_view(),
        name="api-live-source-signal",
    ),
    path(
        "live-sources/<int:pk>/preview-token",
        live_views.LiveSourcePreviewToken.as_view(),
        name="api-live-source-preview-token",
    ),
    # Recurring airtime. Each occurrence becomes an airtime grant; changes
    # to a slot go through an audited request.
    path(
        "recurring-slots",
        recurring_slot_views.RecurringSlotList.as_view(),
        name="api-recurring-slot-list",
    ),
    path(
        "recurring-slots/public",
        recurring_slot_views.PublicRecurringSlotList.as_view(),
        name="api-recurring-slot-public",
    ),
    path(
        "recurring-slots/<int:pk>",
        recurring_slot_views.RecurringSlotDetail.as_view(),
        name="api-recurring-slot-detail",
    ),
    path(
        "recurring-slot-requests/creation/<int:pk>/decision",
        grant_request_views.RecurringSlotCreationRequestDecision.as_view(),
        name="api-recurring-slot-creation-request-decision",
    ),
    path(
        "recurring-slot-requests/ownership/<int:pk>/decision",
        grant_request_views.RecurringSlotOwnershipRequestDecision.as_view(),
        name="api-recurring-slot-ownership-request-decision",
    ),
    path(
        "grant-requests",
        grant_request_views.GrantRequestList.as_view(),
        name="api-grant-request-list",
    ),
    path(
        "grant-requests/airtime",
        grant_request_views.AirtimeGrantRequestCreate.as_view(),
        name="api-airtime-request-create",
    ),
    path(
        "grant-requests/airtime/<int:pk>/decision",
        grant_request_views.AirtimeGrantRequestDecision.as_view(),
        name="api-airtime-request-decision",
    ),
    path(
        "grant-requests/exemption",
        grant_request_views.GrantExemptionRequestCreate.as_view(),
        name="api-exemption-request-create",
    ),
    path(
        "grant-requests/exemption/<int:pk>/decision",
        grant_request_views.GrantExemptionRequestDecision.as_view(),
        name="api-exemption-request-decision",
    ),
    path(
        "recurring-slot-requests",
        recurring_slot_views.RecurringSlotRequestList.as_view(),
        name="api-recurring-slot-request-list",
    ),
    path(
        "recurring-slot-requests/creation",
        recurring_slot_views.RecurringSlotCreationRequestCreate.as_view(),
        name="api-recurring-slot-creation-request-create",
    ),
    path(
        "recurring-slot-requests/ownership",
        recurring_slot_views.RecurringSlotOwnershipRequestCreate.as_view(),
        name="api-recurring-slot-ownership-request-create",
    ),
]
api_patterns += router.urls

api_patterns += [
    # The root of the tvanytime path is the human-readable index rather
    # than a feed, which is the shape /xmltv/ already has and the one a
    # distributor arriving at the bare URL expects. The feeds hang below
    # it, so neither has to be guessed at.
    path(
        "tvanytime",
        tvanytime_views.tvanytime_home,
        name="api-tvanytime-home",
    ),
    path(
        "tvanytime/upcoming",
        tvanytime_views.TVAnytimeUpcomingView.as_view(),
        name="api-tvanytime-upcoming",
    ),
    re_path(
        r"^tvanytime/(?P<year>\d{4})/(?P<month>\d{2})/(?P<day>\d{2})$",
        tvanytime_views.TVAnytimeDateView.as_view(),
        name="api-tvanytime-date",
    ),
]

api_patterns += [
    # drf-spectacular schema and docs UIs, plus DRF's own browsable-API
    # login/logout views - not part of the API surface itself.
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "schema/swagger-ui/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"
    ),
    path("schema/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
]

urlpatterns: list[URLPattern | URLResolver] = [
    # Bare "/api", with no trailing slash, lives outside the include() below
    # since path("api/", ...) can only ever match paths that have the slash.
    path("api", views.api_root, name="api-root"),
    path("api/", include(api_patterns)),
]
