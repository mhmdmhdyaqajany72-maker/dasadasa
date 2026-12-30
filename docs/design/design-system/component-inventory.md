# Component Inventory — Phase 1

این سند موجودی تحویل فاز اول و اقلامی را که عمداً به فاز بعد موکول شده‌اند تفکیک می‌کند.

## Foundation
| گروه | موارد |
|---|---|
| Colors | Brand, Semantic, Surface, Text, Border, Focus, Sidebar |
| Typography | Vazirmatn fallback, size, weight, line-height, numeric/LTR |
| Layout | Spacing, Radius, Border, Shadow, Z-index, Breakpoints |
| Theme | Light, Dark, Theme Toggle |
| Accessibility | Focus Visible, Reduced Motion, Skip Link, Screen Reader Helpers |
| RTL | Logical Properties, RTL Layout, LTR numeric/id helpers |

## Actions
| کامپوننت | Variant / State | Template API |
|---|---|---|
| Button | primary, secondary, outline, ghost, danger, success, warning, info, link | `button(...)` |
| Button Size | sm, md, lg, block | `button(...)` |
| Button State | disabled, loading, icon | `button(...)` |
| Icon Button | default, bordered, danger; sm/md/lg | `icon_button(...)` |
| Link Button | primary, secondary, outline, ghost, link; disabled | `link_button(...)` |
| Button Group | grouped actions | CSS utility |
| Split/Dropdown Action | Bootstrap Dropdown + Button | `render_dropdown(...)` |

## Form Controls
| کامپوننت | قابلیت |
|---|---|
| Input | text, email, password, number, search, url, tel, date, time, datetime-local, month, week |
| Textarea | rows, maxlength, character counter |
| Password Field | show/hide, autocomplete, help, error |
| Select | native single and multiple select |
| Checkbox | single option, checked, required, disabled |
| Checkbox Group | fieldset/legend, multiple selection, error |
| Radio Group | fieldset/legend, selected option, required, disabled |
| Toggle Switch | role=switch, checked, disabled |
| Input Group | prefix/suffix |
| Search Field | native type=search with icon |
| File Field | accept, multiple, max_bytes hint, selected file name |
| Form Field | composable label/help/error wrapper |
| Error Summary | linked list of form errors |

## Feedback and Data Display
| کامپوننت | Variant / State |
|---|---|
| Badge | primary, success, warning, danger, info, neutral |
| Status Badge | status-to-semantic mapping |
| Card | default, raised, interactive |
| Avatar | initials/image; sm/md/lg |
| Progress | bounded value, semantic states |
| Divider | horizontal, labelled, vertical |
| Alert | success, warning, danger, info, neutral; dismissible |
| Toast | success, warning, danger, info; auto-dismiss and manual close |
| Spinner | sm/md/lg |
| Skeleton | text/title/avatar/card |
| Empty State | title, description, optional action |

## Navigation and Overlays
| کامپوننت | رفتار |
|---|---|
| Brand | Logo/wordmark |
| Topbar | page title, breadcrumb, theme, notifications, context toggle |
| Sidebar | grouped navigation, nested details, active state, counts |
| Mobile Drawer | backdrop, Escape, focus trap, body scroll lock |
| Context Panel | optional desktop column, collapsible state, mobile Offcanvas |
| Breadcrumb | semantic navigation |
| Modal | Bootstrap Modal, title/description, body/footer |
| Dropdown | Bootstrap Dropdown with link/button items |
| Tabs | Bootstrap Tab with tablist/tab/tabpanel relationships |
| Tooltip | Bootstrap Tooltip, hover/focus |
| Popover | Bootstrap Popover, click |
| Accordion | native details/summary; keyboard and built-in state |

## Data Utilities
| کامپوننت | کاربرد |
|---|---|
| Data Table | semantic table, responsive wrapper, striped/compact |
| Pagination | previous/current/next and page links |
| Local Filter | DOM-level preview filter; not server search |
| Data Table Marker | display initialization; not server sort/pagination |

## فازهای بعدی (خارج از Phase 1)
- Combobox/Autocomplete و searchable multi-select.
- Jalali Date Picker و Date Range Picker.
- Drag & Drop File Uploader، progress واقعی و upload queue.
- Rich Text/Markdown Editor.
- Charts و Analytics Widgets.
- Advanced Data Grid با sorting/filtering/selection سمت سرور.
- Kanban، Project Timeline و Milestone.
- Course Player، Curriculum Tree.
- Exam Timer، Question Navigator و Gradebook.
- Form Builder، Dynamic Field Renderer.
- Command Palette، Tree View و Calendar.
