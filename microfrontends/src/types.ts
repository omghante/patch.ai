import type React from 'react';

export interface MicrofrontendProps {
  productId?: string;
  environment?: 'development' | 'production';
  source?: {
    remoteEntryUrl: string;
    branch: string;
    version?: string;
    apiGatewayUrl?: string;
  };
  path?: string;
  query?: Record<string, string | string[] | undefined>;
  apiGatewayUrl?: string;
  className?: string;
  style?: React.CSSProperties;
}

