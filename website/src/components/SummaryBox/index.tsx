import React from 'react';
import clsx from 'clsx';
import styles from './styles.module.css';

interface SummaryBoxProps {
  children: React.ReactNode;
}

export default function SummaryBox({ children }: SummaryBoxProps): JSX.Element {
  return (
    <details className={clsx('alert alert--info', styles.summaryBox)}>
      <summary className={styles.summaryTitle}>Summary</summary>
      <div className={styles.summaryContent}>{children}</div>
    </details>
  );
}