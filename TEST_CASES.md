# Test Cases
 
Application under test: Practice Software Testing (Toolshop)
 
## Overview
 
| ID | Scenario | Expected result | Automated by |
|----|----------|-----------------|--------------|
| TC-01 | Register a new user through the API | 201, name, email and phone are saved in the database, password is not stored as plain text | `test_user_registration_persists_in_database` |
| TC-02 | Open the shop with a valid token in `localStorage` | User menu shows the user's name | `test_skip_login` |
| TC-03 | Sign out | Token is removed from `localStorage`, signed-out state is shown | `test_flow_signin_signout` |
| TC-04 | Add a product to the cart | Cart opens with quantity 1 | `test_adding_item_to_cart` |
| TC-05 | Buy one product with cash on delivery | Order confirmation is shown | `test_complete_checkout_flow` |
| TC-06 | Remove one of two cart items, set quantity to 2, then pay | One item remains with quantity 2, order is confirmed | `test_cart_logic` |
| TC-07 | Check a new order through the API | Invoice number is listed in `GET /invoices` | `test_api_payment_confirmation` |
| TC-08 | Guest opens `/account/invoices` | Redirected to the login page | `test_guest_redirected_from_invoices` |
| TC-09 | Call `GET /invoices` with an invalid token | 401 Unauthorized | `test_unauthorized_api_access` |
| TC-10 | Log in with a wrong password | 401 Unauthorized | `test_login_with_wrong_password` |
| TC-11 | Search for "pliers" | Every product name contains "pliers" | `test_search_logic` |
| TC-12 | Search for "xyzabc123" | A "no results" message is shown | `test_search_no_results` |
 
## Not covered
- **Other payment methods:** only cash on delivery is tested, to keep the first version small.
- **Other browsers and mobile screens:** tests run in Chromium only.
- **Performance and load:** out of scope for this project.
