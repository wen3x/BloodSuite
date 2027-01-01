# Organize History with collections

Select a request in **History** and press **Ctrl+L**, or click **Collections**. Enter a name and press **Enter** to create a collection containing that request. When nothing is selected, the new collection starts empty. A request can belong to multiple collections. Its note and mark are shared across them.

![Two collections in the example history](../images/collections.png)

## Collect a filtered set

1. Run `./bloodsuite --demo`. Select the third request and create a collection called `Cart operations`.
2. Click **All history**, press **Ctrl+F**, type `cart` and press **Esc**. Five rows match.
3. Press **Ctrl+L** and choose **Add matches** on the collection. Four rows are added. Request #3 already belongs to this collection.
4. Choose **Open**. The toolbar now shows the collection's name. Search, status filters and sorting apply within this set.
5. Press **Ctrl+L** again and choose **All history** to see every row. Opening a collection or all history clears the previous search and status filter. **Back** leaves the existing filters in place.

## Change a collection

- **Add #** or **Remove #** changes the membership of the selected record. Repeating **Add matches** skips duplicates. Distinct requests with the same URL keep separate identities.
- **Rename** puts the name in the field above the list. Press **Enter** to apply the change. **Delete** requires confirmation and leaves the original requests in History.
- **Add matches** uses the full filtered result at the moment you opened the collection list, including rows outside the visible page. New live requests stay out. When the oldest record leaves the 1,000-row local log it also leaves its collections.
- Each history has its own set of up to 32 collections. Together they can contain 200,000 memberships. Names are unique within a history, case-insensitive, and limited to 96 UTF-8 bytes.

Press **Ctrl+S** to [save a project](projects.md) with its collections. Closing a history, replacing it with another file or quitting discards unsaved changes.
