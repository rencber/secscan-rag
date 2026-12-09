use aes_gcm::aead::{Aead, AeadCore, KeyInit, OsRng};
use aes_gcm::{Aes256Gcm, Key, Nonce};
use sha2::{Digest, Sha256};
use subtle::ConstantTimeEq;

pub struct Vault {
    cipher: Aes256Gcm,
    api_digest: Vec<u8>,
}

impl Vault {
    pub fn from_env() -> Result<Self, String> {
        let raw = std::env::var("VAULT_KEY_HEX").map_err(|_| "VAULT_KEY_HEX missing".to_string())?;
        let key_bytes = hex::decode(raw.trim()).map_err(|_| "bad key hex".to_string())?;
        if key_bytes.len() != 32 {
            return Err("key must be 32 bytes".into());
        }
        let digest_hex = std::env::var("API_TOKEN_SHA256").map_err(|_| "API_TOKEN_SHA256 missing".to_string())?;
        let api_digest = hex::decode(digest_hex.trim()).map_err(|_| "bad digest hex".to_string())?;
        let cipher = Aes256Gcm::new(Key::<Aes256Gcm>::from_slice(&key_bytes));
        Ok(Vault { cipher, api_digest })
    }

    pub fn seal(&self, plaintext: &[u8]) -> Result<Vec<u8>, String> {
        let nonce = Aes256Gcm::generate_nonce(&mut OsRng);
        let ct = self.cipher.encrypt(&nonce, plaintext).map_err(|_| "encrypt failed".to_string())?;
        let mut out = nonce.to_vec();
        out.extend_from_slice(&ct);
        Ok(out)
    }

    pub fn open(&self, blob: &[u8]) -> Result<Vec<u8>, String> {
        if blob.len() < 12 + 16 {
            return Err("blob too short".into());
        }
        let (n, ct) = blob.split_at(12);
        self.cipher.decrypt(Nonce::from_slice(n), ct).map_err(|_| "decrypt failed".to_string())
    }

    pub fn check_token(&self, presented: &str) -> bool {
        let d = Sha256::digest(presented.as_bytes());
        d.as_slice().ct_eq(&self.api_digest).into()
    }
}
