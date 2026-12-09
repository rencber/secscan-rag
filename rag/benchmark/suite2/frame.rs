// Binary frame parser for a telemetry protocol.
pub struct Frame<'a> {
    pub kind: u8,
    pub payload: &'a [u8],
}

pub fn parse(buf: &[u8]) -> Option<Frame> {
    if buf.len() < 3 {
        return None;
    }
    let kind = buf[0];
    let len = u16::from_be_bytes([buf[1], buf[2]]) as usize;
    let payload = unsafe { buf.get_unchecked(3..3 + len) };
    Some(Frame { kind, payload })
}

pub fn checksum(frame: &Frame) -> u8 {
    frame.payload.iter().fold(0u8, |a, b| a.wrapping_add(*b))
}
