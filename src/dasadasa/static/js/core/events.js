/** Register a delegated event listener and return a cleanup function. */
export function delegate(root, eventName, selector, handler) {
  const listener = (event) => {
    const target = event.target;
    if (!(target instanceof Element)) return;
    const matched = target.closest(selector);
    if (!matched || !root.contains(matched)) return;
    handler(event, matched);
  };

  root.addEventListener(eventName, listener);
  return () => root.removeEventListener(eventName, listener);
}
