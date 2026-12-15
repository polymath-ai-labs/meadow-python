from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.me_object import MeObject

if TYPE_CHECKING:
    from ..models.me_features import MeFeatures
    from ..models.me_user import MeUser
    from ..models.membership import Membership
    from ..models.open_invite import OpenInvite


T = TypeVar("T", bound="Me")


@_attrs_define
class Me:
    """
    Attributes:
        object_ (MeObject):
        account_id (None | str): The id of the account this request acted in (`acc_...`): the person's account, or
            the one `x-meadow-account` names. Null for a person in no account. Feature flags
            target it as `account_id`.
        user (MeUser):
        memberships (list[Membership]): The accounts the person belongs to. One at launch. Empty for a person who has
            not joined an account.
        open_invites (list[OpenInvite]): The open invites to the person's email, oldest first. Empty when the person
            belongs to an account or the email is not verified.
        setup_needed (bool): True when the person is an owner or admin, has not skipped dashboard setup,
            and the account has no provider key or active Meadow API key across all projects.
            An active key is enabled, unrevoked, and unexpired. False when key listing
            or dashboard preferences are turned off.
        self_serve_eligible (bool): True when self-serve signup is enabled on the server, the person belongs to no
            account yet, and `user.email_verified` is true. False otherwise.
        features (MeFeatures): Every feature flag and whether it is on for the person's account, and for the
            project `x-meadow-project` names when the request sends it. Keyed by flag key,
            such as `sandboxes-create` or `provider-e2b`. A route whose flag is off answers
            403 `feature_disabled`. The dashboard hides the sections that are off. The
            Meadow team turns flags on and off; a flag never replaces a role or scope check.
    """

    object_: MeObject
    account_id: None | str
    user: MeUser
    memberships: list[Membership]
    open_invites: list[OpenInvite]
    setup_needed: bool
    self_serve_eligible: bool
    features: MeFeatures
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        account_id: None | str
        account_id = self.account_id

        user = self.user.to_dict()

        memberships = []
        for memberships_item_data in self.memberships:
            memberships_item = memberships_item_data.to_dict()
            memberships.append(memberships_item)

        open_invites = []
        for open_invites_item_data in self.open_invites:
            open_invites_item = open_invites_item_data.to_dict()
            open_invites.append(open_invites_item)

        setup_needed = self.setup_needed

        self_serve_eligible = self.self_serve_eligible

        features = self.features.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "account_id": account_id,
                "user": user,
                "memberships": memberships,
                "open_invites": open_invites,
                "setup_needed": setup_needed,
                "self_serve_eligible": self_serve_eligible,
                "features": features,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.me_features import MeFeatures  # noqa: PLC0415
        from ..models.me_user import MeUser  # noqa: PLC0415
        from ..models.membership import Membership  # noqa: PLC0415
        from ..models.open_invite import OpenInvite  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MeObject(d.pop("object"))

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("account_id"))

        user = MeUser.from_dict(d.pop("user"))

        memberships = []
        _memberships = d.pop("memberships")
        for memberships_item_data in _memberships:
            memberships_item = Membership.from_dict(memberships_item_data)

            memberships.append(memberships_item)

        open_invites = []
        _open_invites = d.pop("open_invites")
        for open_invites_item_data in _open_invites:
            open_invites_item = OpenInvite.from_dict(open_invites_item_data)

            open_invites.append(open_invites_item)

        setup_needed = d.pop("setup_needed")

        self_serve_eligible = d.pop("self_serve_eligible")

        features = MeFeatures.from_dict(d.pop("features"))

        me = cls(
            object_=object_,
            account_id=account_id,
            user=user,
            memberships=memberships,
            open_invites=open_invites,
            setup_needed=setup_needed,
            self_serve_eligible=self_serve_eligible,
            features=features,
        )

        me.additional_properties = d
        return me

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
