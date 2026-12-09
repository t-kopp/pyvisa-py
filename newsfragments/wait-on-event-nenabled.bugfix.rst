``wait_on_event()`` returns ``VI_ERROR_NENABLED`` at once for an event type that is not enabled for the queue mechanism, instead of waiting for the whole timeout and returning ``VI_ERROR_TMO``.
